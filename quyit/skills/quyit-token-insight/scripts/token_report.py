#!/usr/bin/env python3
"""Báo cáo token và chi phí ước tính từ log JSONL của một project Claude Code (chỉ đọc log)."""
import argparse
import json
import math
import os
import re
import statistics
import sys
import urllib.request
from datetime import date, datetime
from pathlib import Path

FIELDS = ("input", "output", "read", "create", "w5m", "w1h")
PRICES_URL = "https://models.dev/api.json"
# [nqdev] cùng một ID, các provider bán lại để giá khác nhau nên chỉ lấy giá của hãng làm ra model
VENDORS = {
    "anthropic": ("claude-",), "openai": ("gpt-", "o1", "o3", "o4", "codex-"),
    "google": ("gemini-", "gemma-"), "xai": ("grok-",), "deepseek": ("deepseek-",),
    "mistral": ("mistral-", "ministral-", "magistral-", "codestral-", "devstral-", "pixtral-"),
    "alibaba": ("qwen",), "moonshotai": ("kimi-",), "zai": ("glm-",), "minimax": ("minimax-",),
}
KINDS = ("Input", "Output", "Cache read", "Cache ghi 5 phút", "Cache ghi 1 giờ", "Cache ghi không rõ loại")


def fail(message):
    sys.exit("Lỗi: " + message)


def default_log_dir():
    config = os.environ.get("CLAUDE_CONFIG_DIR") or str(Path.home() / ".claude")
    projects = Path(config) / "projects"
    name = re.sub(r"[^A-Za-z0-9]", "-", os.getcwd())
    found = [p for p in projects.glob("*") if p.is_dir() and p.name.lower() == name.lower()]
    exact = [p for p in found if p.name == name]
    if exact or len(found) == 1:
        return (exact or found)[0]
    fail(f"không thấy thư mục log '{name}' trong {projects}. Chạy từ thư mục gốc của project.")


def clean(text):
    # [nqdev] giá trị lấy từ log không được làm vỡ bảng Markdown
    return re.sub(r"[|`<>\[\]\r\n]", "", str(text))[:60]


def label(raw):
    # [nqdev] ARN của Bedrock chứa AWS account ID (12 chữ số), không được đưa vào báo cáo
    name = raw.rsplit("/", 1)[-1] if raw.startswith("arn:") else raw
    return clean(re.sub(r"\d{12}", "***", name) or "không rõ")


def num(value):
    return value if type(value) is int and value > 0 else 0


def when(text):
    try:
        stamp = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        return None
    # [nqdev] mốc thiếu múi giờ không trừ được với mốc có múi giờ
    return stamp if stamp.tzinfo else None


def read_file(path, root, stats):
    """Trả về thông tin một file và các request theo đúng thứ tự dòng."""
    parts = path.relative_to(root).parts
    sub = "subagents" in parts[:-1]
    at = parts.index("subagents") if sub else 0
    info = {"key": path.relative_to(root).as_posix(), "sub": sub,
            "session": parts[at - 1] if at else path.stem, "fork": False, "requests": []}
    account, seen = None, set()
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except (ValueError, RecursionError):
                row = None
            if not isinstance(row, dict):
                stats["bad_lines"] += 1
                continue
            info["fork"] |= bool(row.get("forkedFrom"))
            if row.get("type") == "session-owner":
                account = row.get("accountUuid") or account
            if row.get("type") != "assistant":
                continue
            message = row.get("message")
            message = message if isinstance(message, dict) else {}
            if message.get("model") == "<synthetic>":
                continue
            rid, usage = row.get("requestId"), message.get("usage")
            if (not isinstance(rid, str) or not rid or not isinstance(usage, dict)
                    or any(type(usage.get(k)) is not int for k in ("input_tokens", "output_tokens"))):
                stats["skipped"].add(rid if isinstance(rid, str) and rid else (info["key"], line))
                continue
            # [nqdev] một request ghi nhiều dòng: chỉ dòng đầu quyết định tài khoản
            if rid in seen:
                continue
            seen.add(rid)
            split = usage.get("cache_creation")
            split = split if isinstance(split, dict) else {}
            w5m = num(split.get("ephemeral_5m_input_tokens"))
            w1h = num(split.get("ephemeral_1h_input_tokens"))
            info["requests"].append({
                "id": rid, "copy": bool(row.get("forkedFrom")), "account": account,
                "time": when(row.get("timestamp")),
                "model": label(str(message.get("model") or "")),
                "raw": str(message.get("model") or ""),
                "input": num(usage.get("input_tokens")), "output": num(usage.get("output_tokens")),
                "read": num(usage.get("cache_read_input_tokens")),
                "create": max(num(usage.get("cache_creation_input_tokens")), w5m + w1h),
                "w5m": w5m, "w1h": w1h,
            })
    return info


def add(table, key, request):
    row = table.setdefault(key, dict.fromkeys(FIELDS + ("count",), 0))
    for field in FIELDS:
        row[field] += request[field]
    row["count"] += 1


def total(row):
    return row["input"] + row["output"] + row["read"] + row["create"]


def context(row):
    return row["input"] + row["read"] + row["create"]


def analyze(log_dir):
    stats = {"bad_lines": 0, "skipped": set()}
    files = [read_file(p, log_dir, stats) for p in sorted(log_dir.rglob("*.jsonl")) if p.is_file()]

    # [nqdev] ưu tiên dòng gốc; mọi dòng đều là bản sao thì vẫn giữ request, chọn theo đường dẫn
    owner = {}
    for info in files:
        for request in info["requests"]:
            rank = (request["copy"], info["sub"], info["key"])
            if request["id"] not in owner or rank < owner[request["id"]][0]:
                owner[request["id"]] = (rank, info, request)
    if not owner:
        fail(f"đọc {len(files)} file log nhưng không có request nào. Không ghi báo cáo.")

    everything, models, kinds, sessions = {}, {}, {}, {}
    for _, info, request in owner.values():
        add(everything, "all", request)
        add(models, request["model"], request)
        add(kinds, "subagent" if info["sub"] else "session chính", request)
        add(sessions, info["session"], request)

    opened, firsts, switches, reopens, labels = [], [], [], [], {}
    for info in files:
        if info["sub"]:
            continue
        first = info["requests"][:1]
        if first and not info["fork"] and owner[first[0]["id"]][1] is info:
            opened.append((info["session"], context(first[0])))
            firsts.append(first[0])
        previous, reopened = None, False
        for request in info["requests"]:
            if request["copy"] or owner[request["id"]][1] is not info:
                # [nqdev] file fork có thể ghi chủ mới trước các dòng chép nên tài khoản phải lấy từ dòng gốc
                origin = owner[request["id"]][2]
                previous = origin if origin["account"] and not origin["copy"] else None
                reopened = request["copy"]
                continue
            if not request["account"]:
                previous = None
                continue
            if previous and previous["account"] != request["account"]:
                switches.append((info["session"], previous, request))
            elif previous and reopened:
                reopens.append((info["session"], previous, request))
            previous, reopened = request, False

    times = sorted(r["time"] for _, _, r in owner.values() if r["time"])
    for pairs in (switches, reopens):
        pairs.sort(key=lambda s: (s[2]["time"].timestamp() if s[2]["time"] else 0, s[0]))
    for _, before, after in switches + reopens:
        for account in (before["account"], after["account"]):
            labels.setdefault(account, chr(65 + len(labels)) if len(labels) < 26 else f"TK{len(labels) + 1}")

    return {
        "all": everything["all"], "models": models, "kinds": kinds, "sessions": sessions,
        "opened": sorted(opened), "switches": switches, "reopens": reopens, "labels": labels,
        "requests": [(info["session"], request) for _, info, request in owner.values()], "firsts": firsts,
        "range": (times[0], times[-1]) if times else None, "files": len(files),
        "bad_lines": stats["bad_lines"],
        "skipped": len({k for k in stats["skipped"] if not (isinstance(k, str) and k in owner)}),
        "has_account": any(r["account"] for info in files if not info["sub"] for r in info["requests"]),
    }


def hit(row):
    return f"{row['read'] / context(row):.1%}" if context(row) else "không có dữ liệu"


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(f"{c:,}" if isinstance(c, (int, float)) else c for c in row) + " |"
              for row in rows]
    return "\n".join(lines)


def breakdown(label, groups, limit=None):
    ranked = sorted(groups.items(), key=lambda g: (-total(g[1]), g[0]))[:limit]
    return table(
        [label, "Request", "Input", "Output", "Cache read", "Cache creation", "Tổng", "Cache hit"],
        [[clean(name[:8] if limit else name), r["count"], r["input"], r["output"], r["read"],
          r["create"], total(r), hit(r)] for name, r in ranked])


def pair_table(pairs, labels):
    rows = []
    for session, before, after in pairs:
        gap = (after["time"] - before["time"]).total_seconds() if before["time"] and after["time"] else None
        causes = []
        if gap is not None and gap > 3600:
            causes.append("cách hơn 1 giờ")
        if before["model"] != after["model"]:
            causes.append("đổi model")
        rows.append([
            clean(session[:8]), f"{labels[before['account']]} → {labels[after['account']]}",
            f"{before['read']:,} → {after['read']:,}", f"{before['create']:,} → {after['create']:,}",
            "không rõ" if gap is None else f"{gap / 60:,.1f} phút",
            f"{before['model']} → {after['model']}",
            "có nguyên nhân khác: " + ", ".join(causes) if causes else "-"])
    return table(["Session", "Tài khoản", "Cache read", "Cache creation", "Khoảng cách", "Model", "Ghi chú"], rows)


def render(data):
    all_ = data["all"]
    span = " đến ".join(t.strftime("%Y-%m-%d") for t in data["range"]) if data["range"] else "không rõ"
    out = [
        "# Báo cáo token của project Claude Code",
        f"- Request đầu và cuối trong log còn lại (UTC): {span}",
        f"- File log: {data['files']:,}. Dòng hỏng bị bỏ qua: {data['bad_lines']:,}. "
        f"Request/dòng thiếu trường bị bỏ qua: {data['skipped']:,}.",
        "",
        "## Báo cáo 1: Hiệu quả token",
        table(["Chỉ số", "Token"], [
            ["Input", all_["input"]], ["Output", all_["output"]], ["Cache read", all_["read"]],
            ["Cache creation", all_["create"]], ["- loại 5m", all_["w5m"]], ["- loại 1h", all_["w1h"]],
            ["- không rõ loại", all_["create"] - all_["w5m"] - all_["w1h"]], ["Tổng", total(all_)]]),
        "",
        f"Request: {all_['count']:,}. Tỷ lệ cache hit = cache read / (input + cache read + cache creation): {hit(all_)}.",
        "",
        "### Theo model",
        breakdown("Model", data["models"]),
        "",
        "### Session chính và subagent",
        breakdown("Nhóm", data["kinds"]),
        "",
        "### 10 session tốn nhất (theo tổng token, gồm subagent của session)",
        breakdown("Session", data["sessions"], 10),
        "",
        "## Báo cáo 2: Token tiêu hao",
        "### Mở session mới",
        ("Token ngữ cảnh (input + cache read + cache creation) của request đầu tiên mỗi session chính, "
         "không tính session fork. **Con số này gồm cả tin nhắn đầu tiên của người dùng.**"),
        "",
    ]
    values = [value for _, value in data["opened"]]
    if values:
        out += [f"{len(values)} session. Trung vị: {statistics.median(values):,}. "
                f"Thấp nhất: {min(values):,}. Cao nhất: {max(values):,}.", "",
                table(["Session", "Token"], [[clean(s[:8]), v] for s, v in data["opened"]])]
    else:
        out.append("Không có dữ liệu.")
    out += ["", "### Đổi tài khoản giữa session"]
    if data["switches"]:
        out += [f"{len(data['switches'])} lần đổi. Mỗi ô là request ngay trước → ngay sau. "
                "Session là file log chứa request ngay sau.", "",
                pair_table(data["switches"], data["labels"]),
                "",
                ("Số đo này chưa đủ để kết luận đổi tài khoản làm mất cache: cache cũng mất khi hết hạn "
                 "(loại 5m chỉ giữ khoảng 5 phút) hoặc khi đổi model. Đổi tài khoản thường đi kèm "
                 "mở lại session, mà bản thân việc mở lại cũng có thể làm mất cache.")]
    else:
        out.append("Không có dữ liệu: không thấy lần đổi tài khoản nào trong log."
                   + ("" if data["has_account"] else " Log không ghi thông tin tài khoản."))
    out += ["", "### Mở lại session, không đổi tài khoản (đối chứng)",
            pair_table(data["reopens"], data["labels"]) if data["reopens"] else "Không có dữ liệu để so sánh."]
    return "\n".join(out) + "\n"


def fetch_prices():
    """Trả về (bảng giá, None) hoặc (None, lý do ngắn). Chỉ tải về, không gửi gì từ log."""
    query = urllib.request.Request(PRICES_URL, headers={"User-Agent": "token-report"})
    try:
        with urllib.request.urlopen(query, timeout=30) as response:
            prices = json.load(response)
    except Exception as error:  # [nqdev] chi phí là phần phụ; chỉ giữ tên lỗi để không lộ proxy/đường dẫn
        return None, type(error).__name__
    providers = prices.values() if isinstance(prices, dict) else ()
    if any(isinstance(p, dict) and isinstance(p.get("models"), dict) for p in providers):
        return prices, None
    return None, "dữ liệu sai cấu trúc"


def model_id(raw):
    return re.sub(r"\[[^\]]*\]$", "", raw.rsplit("/", 1)[-1]).lower()


def find_cost(prices, name):
    """Trả về mục cost của model ở provider của hãng, None nếu không xác định được."""
    vendor = next((v for v, prefixes in VENDORS.items() if name.startswith(prefixes)), None)
    provider = prices.get(vendor)
    models = provider.get("models") if isinstance(provider, dict) else None
    if not isinstance(models, dict):
        return None
    for key, model in models.items():
        if key.lower() == name:
            return model.get("cost") if isinstance(model, dict) else None
    return None


def price(value):
    # [nqdev] dữ liệu ngoài: loại bool, số âm, NaN và số lớn đến mức tràn float
    return value if type(value) in (int, float) and 0 <= value <= 1e9 else None


def rates(cost, prompt):
    """Bảng giá áp dụng cho một độ dài prompt; {} khi cấu trúc lạ."""
    if not isinstance(cost, dict):
        return {}
    tiers = cost.get("tiers", [])
    if not isinstance(tiers, list):
        return {}
    chosen, above = cost, -1
    for item in tiers:
        tier = item.get("tier") if isinstance(item, dict) else None
        if not isinstance(tier, dict):
            return {}
        if tier.get("type") != "context":
            continue
        size = price(tier.get("size"))
        if size is None:
            return {}
        if prompt > size > above:
            chosen, above = item, size
    return chosen


def charge(request, cost, claude):
    """Số token và USD theo từng loại trong KINDS; USD là None khi thiếu giá cho loại có token."""
    rate = rates(cost, context(request))
    base, write = price(rate.get("input")), price(rate.get("cache_write"))
    # [nqdev] models.dev chỉ có giá cache 5 phút; Claude API tính cache 1 giờ bằng 2 lần input
    hour = (None if base is None else 2 * base) if claude else write
    tokens = (request["input"], request["output"], request["read"], request["w5m"], request["w1h"],
              request["create"] - request["w5m"] - request["w1h"])
    unit = (base, price(rate.get("output")), price(rate.get("cache_read")), write, hour, write)
    if any(n and u is None for n, u in zip(tokens, unit)):
        return tokens, None
    return tokens, [n * u / 1e6 if n else 0.0 for n, u in zip(tokens, unit)]


def estimate(data, prices):
    result = {"total": 0.0, "count": 0, "models": {}, "sessions": {}, "unpriced": {},
              "tokens": [0] * len(KINDS), "kinds": [0.0] * len(KINDS), "firsts": []}
    costs = {}

    def bill(request):
        name = model_id(request["raw"])
        if name not in costs:
            costs[name] = find_cost(prices, name)
        if costs[name] is None:
            return None, None
        return charge(request, costs[name], name.startswith("claude-"))

    for session, request in data["requests"]:
        tokens, usd_ = bill(request)
        if usd_ is None:
            add(result["unpriced"], request["model"], request)
            continue
        value = sum(usd_)
        result["total"] += value
        result["count"] += 1
        result["tokens"] = [a + b for a, b in zip(result["tokens"], tokens)]
        result["kinds"] = [a + b for a, b in zip(result["kinds"], usd_)]
        for group, key in (("models", request["model"]), ("sessions", session)):
            row = result[group].setdefault(key, [0, 0.0])
            row[0] += 1
            row[1] += value
    for request in data["firsts"]:
        usd_ = bill(request)[1]
        if usd_ is not None:
            result["firsts"].append(sum(usd_))
    return result


def usd(value):
    if 0 < value < 0.01:
        return f"${value:.{1 - math.floor(math.log10(value))}f}"
    return f"${value:,.2f}"


def cost_table(label, groups, limit=None):
    ranked = sorted(groups.items(), key=lambda g: (-g[1][1], g[0]))[:limit]
    return table([label, "Request", "USD"],
                 [[clean(name[:8] if limit else name), count, usd(value)] for name, (count, value) in ranked])


def render_cost(data, prices, error=None):
    out = ["## Báo cáo 3: Chi phí ước tính (USD)"]
    if prices is None:
        return "\n".join(out + [f"Không lấy được giá từ {PRICES_URL} ({error})."]) + "\n"
    result = estimate(data, prices)
    missing = result["unpriced"].values()
    gap = (f"{sum(r['count'] for r in missing):,} request ({sum(map(total, missing)):,} token) không có giá"
           if missing else "")
    if result["count"]:
        head = f"**Tổng ước tính: {usd(result['total'])}** cho {result['count']:,} request"
        head += f", **chưa gồm** {gap}." if gap else "."
    else:
        head = f"**Không có tổng:** {gap}."
    out += [head, "",
            ("Đây là quy đổi theo giá API công khai, **không phải hoá đơn**; dùng gói thuê bao thì số tiền "
             "thật trả khác. Giá hiện tại được áp cho mọi request cũ. Chỉ tính request có usage trong log; "
             "Claude Code có thể đã dùng nhiều token hơn."),
            f"Nguồn giá: {PRICES_URL}, lấy ngày {date.today().isoformat()}."]
    if result["tokens"][-1]:
        out.append(f"{result['tokens'][-1]:,} token cache ghi không rõ loại tính theo giá cache_write "
                   "(5 phút); chi phí thật có thể cao hơn.")
    if result["count"]:
        values = result["firsts"]
        out += ["", "### Theo model", cost_table("Model", result["models"]),
                "", "### Theo loại token",
                table(["Loại", "Token", "USD"],
                      [[k, n, usd(v)] for k, n, v in zip(KINDS, result["tokens"], result["kinds"])]),
                "", "### 10 session tốn tiền nhất (gồm subagent của session)",
                cost_table("Session", result["sessions"], 10),
                "", "### Mở session mới",
                (f"Trung vị chi phí request đầu tiên: {usd(statistics.median(values))} "
                 f"({len(values)} trên {len(data['firsts'])} session mới có giá)."
                 if values else "Không có dữ liệu.")]
    if gap:
        out += ["", "### Không có giá (không nằm trong tổng)", breakdown("Model", result["unpriced"])]
    return "\n".join(out) + "\n"


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="file Markdown đích (chưa tồn tại)")
    parser.add_argument("--log-dir", type=Path, help="thư mục log (mặc định suy từ thư mục đang đứng)")
    args = parser.parse_args(argv)
    log_dir = args.log_dir or default_log_dir()
    if not log_dir.is_dir():
        fail(f"không thấy thư mục log: {log_dir}")
    data = analyze(log_dir)
    report = render(data) + "\n" + render_cost(data, *fetch_prices())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(args.output, "x", encoding="utf-8", newline="\n") as handle:
            handle.write(report)
    except FileExistsError:
        fail(f"file đã tồn tại, không ghi đè: {args.output}")
    print(report, end="")


if __name__ == "__main__":
    main()
