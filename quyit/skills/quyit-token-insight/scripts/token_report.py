#!/usr/bin/env python3
"""Báo cáo token từ log JSONL của một project Claude Code (chỉ đọc log)."""
import argparse
import json
import os
import re
import statistics
import sys
from datetime import datetime
from pathlib import Path

FIELDS = ("input", "output", "read", "create", "w5m", "w1h")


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
                "model": clean(message.get("model") or "không rõ"),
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

    opened, switches, labels = [], [], {}
    for info in files:
        if info["sub"]:
            continue
        first = info["requests"][:1]
        if first and not info["fork"] and owner[first[0]["id"]][1] is info:
            opened.append((info["session"], context(first[0])))
        previous = None
        for request in info["requests"]:
            # [nqdev] bản sao trong file fork không phải một lần chạy thật nên cắt chuỗi so sánh
            if request["copy"] or owner[request["id"]][1] is not info:
                previous = None
                continue
            if not request["account"]:
                continue
            if previous and previous["account"] != request["account"]:
                switches.append((info["session"], previous, request))
            previous = request

    times = sorted(r["time"] for _, _, r in owner.values() if r["time"])
    switches.sort(key=lambda s: (s[2]["time"].timestamp() if s[2]["time"] else 0, s[0]))
    for _, before, after in switches:
        for account in (before["account"], after["account"]):
            labels.setdefault(account, chr(65 + len(labels)) if len(labels) < 26 else f"TK{len(labels) + 1}")

    return {
        "all": everything["all"], "models": models, "kinds": kinds, "sessions": sessions,
        "opened": sorted(opened), "switches": switches, "labels": labels,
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
        "Token ngữ cảnh (input + cache read + cache creation) của request đầu tiên mỗi session chính, "
        "không tính session fork. **Con số này gồm cả tin nhắn đầu tiên của người dùng.**",
        "",
    ]
    values = [value for _, value in data["opened"]]
    if values:
        out += [f"{len(values)} session. Trung vị: {statistics.median(values):,}. "
                f"Thấp nhất: {min(values):,}. Cao nhất: {max(values):,}.", "",
                table(["Session", "Token"], [[clean(s[:8]), v] for s, v in data["opened"]])]
    else:
        out.append("Không có dữ liệu.")
    out += ["", "### Đổi tài khoản trong cùng session"]
    if data["switches"]:
        rows = []
        for session, before, after in data["switches"]:
            gap = (after["time"] - before["time"]).total_seconds() if before["time"] and after["time"] else None
            causes = []
            if gap is not None and gap > 3600:
                causes.append("cách hơn 1 giờ")
            if before["model"] != after["model"]:
                causes.append("đổi model")
            rows.append([
                clean(session[:8]),
                f"{data['labels'][before['account']]} → {data['labels'][after['account']]}",
                f"{before['read']:,} → {after['read']:,}", f"{before['create']:,} → {after['create']:,}",
                "không rõ" if gap is None else f"{gap / 60:,.1f} phút",
                f"{before['model']} → {after['model']}",
                "có nguyên nhân khác: " + ", ".join(causes) if causes else "-"])
        out += [f"{len(rows)} lần đổi. Mỗi ô là request ngay trước → ngay sau.", "",
                table(["Session", "Tài khoản", "Cache read", "Cache creation", "Khoảng cách", "Model", "Ghi chú"], rows),
                "",
                "Số đo này chưa đủ để kết luận đổi tài khoản làm mất cache: cache cũng mất khi hết hạn "
                "(loại 5m chỉ giữ khoảng 5 phút) hoặc khi đổi model."]
    else:
        out.append("Không có dữ liệu: không thấy lần đổi tài khoản nào trong log."
                   + ("" if data["has_account"] else " Log không ghi thông tin tài khoản."))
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
    report = render(analyze(log_dir))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(args.output, "x", encoding="utf-8", newline="\n") as handle:
            handle.write(report)
    except FileExistsError:
        fail(f"file đã tồn tại, không ghi đè: {args.output}")
    print(report, end="")


if __name__ == "__main__":
    main()
