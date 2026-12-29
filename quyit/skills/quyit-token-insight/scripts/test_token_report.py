import contextlib
import importlib.util
import io
import json
import os
import re
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

# [nqdev] không để __pycache__ rơi vào thư mục skill
sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve().parent / "token_report.py"
spec = importlib.util.spec_from_file_location("token_report", SCRIPT)
report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report)
FETCH = report.fetch_prices
M = 1_000_000


def book(**providers):
    return {name: {"models": {key: {"cost": cost} for key, cost in models.items()}}
            for name, models in providers.items()}


BASE = {"input": 4, "output": 20, "cache_read": 0.2, "cache_write": 5}
TIERED = {"input": 0.1, "output": 0.5, "cache_read": 0.01, "cache_write": 0.125, "tiers": [
    {"input": 9, "output": 9, "cache_read": 9, "cache_write": 9, "tier": {"type": "context", "size": 500000}},
    {"input": 0.5, "output": 2.5, "cache_read": 0.05, "cache_write": 0.625,
     "tier": {"type": "context", "size": 100000}}]}
PRICES = book(anthropic={"claude-x": BASE, "claude-tier": TIERED},
              google={"gemini-x": {"input": 2, "output": 8, "cache_read": 0, "cache_write": 3}},
              openai={"gpt-x": {"input": 2, "output": 8}},
              reseller={"claude-y": BASE, "gpt-y": BASE, "unknown-x": BASE})


def owner(account):
    return {"type": "session-owner", "accountUuid": account}


def req(rid, minute=0, inp=1, out=2, read=3, w5m=4, w1h=5, model="model-x", fork=False):
    row = {"type": "assistant", "requestId": rid,
           "timestamp": f"2026-01-01T{minute // 60:02d}:{minute % 60:02d}:00.000Z",
           "message": {"model": model, "content": "noi dung bi mat user@example.com", "usage": {
               "input_tokens": inp, "output_tokens": out, "cache_read_input_tokens": read,
               "cache_creation_input_tokens": w5m + w1h,
               "cache_creation": {"ephemeral_5m_input_tokens": w5m, "ephemeral_1h_input_tokens": w1h}}}}
    if fork:
        row["forkedFrom"] = {"sessionId": "origin"}
    return row


class TokenReportTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.logs = self.root / "logs"
        self.logs.mkdir()
        # [nqdev] test không được ra mạng
        patcher = mock.patch.object(report, "fetch_prices", return_value=(PRICES, None))
        patcher.start()
        self.addCleanup(patcher.stop)

    def write(self, name, *rows):
        path = self.logs / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join((r if isinstance(r, str) else json.dumps(r)) + "\n" for r in rows),
                        encoding="utf-8")

    def analyze(self):
        return report.analyze(self.logs)

    def cli(self, *args):
        """Chạy main trong tiến trình; trả về (mã lỗi hoặc 0, stdout)."""
        out = io.TextIOWrapper(io.BytesIO(), encoding="utf-8", newline="\n")
        code = 0
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                report.main([str(a) for a in args])
            except SystemExit as error:
                code = error.code
        out.flush()
        return code, out.buffer.getvalue().decode("utf-8")

    def estimate(self, *rows, prices=PRICES):
        self.write("s.jsonl", *rows)
        return report.estimate(self.analyze(), prices)

    def test_duplicate_lines_count_once_and_subagent_is_separate(self):
        self.write("s-main.jsonl", req("r1"), req("r1"), req("r1"), req("r2"))
        self.write("s-main/subagents/agent-a.jsonl", req("r3", inp=100))
        data = self.analyze()
        self.assertEqual(data["all"]["count"], 3)
        self.assertEqual((data["all"]["input"], data["all"]["output"], data["all"]["read"],
                          data["all"]["create"], data["all"]["w5m"], data["all"]["w1h"]),
                         (102, 6, 9, 27, 12, 15))
        self.assertEqual(report.total(data["kinds"]["subagent"]), 114)
        self.assertEqual(report.total(data["kinds"]["session chính"]), 30)
        self.assertEqual(report.total(data["sessions"]["s-main"]), 144)
        self.assertEqual(data["opened"], [("s-main", 13)])
        self.assertEqual(report.hit(data["all"]), "6.5%")

    def test_fork_counts_once_for_origin(self):
        # tên file fork xếp trước file gốc để bắt lỗi chọn theo thứ tự đọc
        self.write("a-fork.jsonl", owner("u2"), req("r1", fork=True), req("r2", inp=10))
        self.write("b-origin.jsonl", owner("u1"), req("r1"))
        data = self.analyze()
        self.assertEqual(data["all"]["count"], 2)
        self.assertEqual(data["sessions"]["b-origin"]["count"], 1)
        self.assertEqual(data["opened"], [("b-origin", 13)])
        # tài khoản "trước" lấy từ file gốc dù file fork ghi chủ mới ở đầu
        self.assertEqual([(s, b["account"], b["id"], a["account"], a["id"]) for s, b, a in data["switches"]],
                         [("a-fork", "u1", "r1", "u2", "r2")])
        self.assertEqual(data["reopens"], [])
        self.assertIn("Không có dữ liệu để so sánh.", report.render(data))

    def test_fork_same_account_is_a_control_not_a_switch(self):
        self.write("a.jsonl", owner("u1"), req("r1", read=500))
        self.write("b.jsonl", owner("u1"), req("r1", read=500, fork=True), req("r2", 7, read=20), req("r3", 8))
        # bảng đối chứng vẫn hiện khi không có lần đổi nào
        self.assertIn("| b | A → A | 500 → 20 |", report.render(self.analyze()))
        self.write("c.jsonl", owner("u2"), req("r2", 7, read=20, fork=True), req("r4", 9))
        data = self.analyze()
        self.assertEqual([(s, b["id"], a["id"]) for s, b, a in data["reopens"]], [("b", "r1", "r2")])
        self.assertEqual([(s, b["id"], a["id"]) for s, b, a in data["switches"]], [("c", "r2", "r4")])
        self.assertIn("(đối chứng)\n| Session | Tài khoản |", report.render(data))
        self.assertIn("| b | A → A | 500 → 20 | 9 → 9 | 7.0 phút | model-x → model-x | - |", report.render(data))

    def test_nested_fork_counts_each_switch_once(self):
        self.write("a.jsonl", owner("u1"), req("r1"))
        self.write("b.jsonl", owner("u2"), req("r1", fork=True), req("r2", 1))
        self.write("c.jsonl", owner("u3"), req("r1", fork=True), req("r2", 1, fork=True), req("r3", 2), req("r4", 3))
        data = self.analyze()
        self.assertEqual([(s, b["id"], a["id"]) for s, b, a in data["switches"]],
                         [("b", "r1", "r2"), ("c", "r2", "r3")])
        self.assertEqual(data["reopens"], [])

    def test_fork_with_unknown_origin_account_is_not_guessed(self):
        self.write("a.jsonl", req("r1"))
        self.write("b.jsonl", owner("u2"), req("r1", fork=True), req("r2", 1))
        self.write("c.jsonl", owner("u1"), req("gone", fork=True), owner("u2"), req("r3", 2))
        # r5 không rõ tài khoản nên r4 và r6 không phải cặp liền nhau
        self.write("d.jsonl", owner("u1"), req("r4"))
        self.write("e.jsonl", req("r4", fork=True), req("r5", 1), owner("u2"), req("r6", 2))
        # dòng chép không có forkedFrom thì không chắc là mở lại session
        self.write("f.jsonl", owner("u1"), req("r4"), req("r7", 3))
        data = self.analyze()
        self.assertEqual((data["switches"], data["reopens"]), ([], []))

    def test_fork_with_deleted_origin_keeps_requests(self):
        for name in ("b-fork.jsonl", "a-fork.jsonl"):
            self.write(name, owner("u1"), req("r1", fork=True), owner("u2"), req("r2", fork=True))
        data = self.analyze()
        self.assertEqual(data["all"]["count"], 2)
        self.assertEqual(data["sessions"]["a-fork"]["count"], 2)
        self.assertEqual((data["opened"], data["switches"]), ([], []))

    def test_session_starting_with_foreign_request_is_not_a_new_session(self):
        self.write("a.jsonl", req("r1"))
        self.write("b.jsonl", req("r1"), req("r2"))
        self.assertEqual(self.analyze()["opened"], [("a", 13)])

    def test_account_switch(self):
        self.write("s.jsonl", owner("secret-uuid-one"), req("r1", 0, read=500, w5m=0, w1h=10),
                   owner("secret-uuid-two"), req("r2", 90, read=0, w5m=0, w1h=510, model="model-y"))
        data = self.analyze()
        (session, before, after), = data["switches"]
        self.assertEqual((session, before["read"], after["read"], before["create"], after["create"]),
                         ("s", 500, 0, 10, 510))
        text = report.render(data)
        self.assertIn("| s | A → B | 500 → 0 | 10 → 510 | 90.0 phút | model-x → model-y | "
                      "có nguyên nhân khác: cách hơn 1 giờ, đổi model |", text)

    def test_repeated_lines_do_not_fake_a_switch(self):
        self.write("s.jsonl", owner("u1"), req("r1"), owner("u2"), req("r1"), owner("u1"), req("r2"))
        data = self.analyze()
        self.assertEqual(data["switches"], [])
        self.assertIn("Không có dữ liệu: không thấy lần đổi tài khoản", report.render(data))

    def test_synthetic_broken_and_missing_fields(self):
        synthetic = {"type": "assistant", "message": {"model": "<synthetic>", "usage": {
            "input_tokens": 999, "output_tokens": 999}}}
        no_usage = {"type": "assistant", "requestId": "r9", "message": {"model": "model-x"}}
        self.write("s.jsonl", synthetic, "{hỏng", "[1, 2]", "7", no_usage, no_usage,
                   {"type": "assistant", "requestId": "r8", "message": "x"}, req("r1"))
        data = self.analyze()
        self.assertEqual((data["all"]["count"], report.total(data["all"])), (1, 15))
        self.assertEqual((data["bad_lines"], data["skipped"]), (3, 2))

    def test_model_name_hides_aws_account(self):
        arn = "arn:aws:bedrock:us-east-1:123456789012:"
        self.write("s.jsonl", req("r1", model=arn + "inference-profile/us.anthropic.claude-x"),
                   req("r2", model=arn + "custom"), req("r3", model="claude-haiku-4-5-20251001"))
        data = self.analyze()
        self.assertEqual(set(data["models"]), {"us.anthropic.claude-x", "arn:aws:bedrock:us-east-1:***:custom",
                                               "claude-haiku-4-5-20251001"})
        self.assertNotIn("123456789012", report.render(data) + report.render_cost(data, PRICES))

    def test_zero_denominator(self):
        self.write("s.jsonl", req("r1", inp=0, read=0, w5m=0, w1h=0))
        self.assertEqual(report.hit(self.analyze()["all"]), "không có dữ liệu")

    def test_cli_writes_private_report_and_never_overwrites(self):
        self.write("abcdefgh-1234.jsonl", owner("secret-uuid-one"), req("r1"),
                   owner("secret-uuid-two"), req("r2", 1))
        target = self.root / "draft" / "report.md"
        code, out = self.cli(target, "--log-dir", self.logs)
        self.assertEqual(code, 0, out)
        text = target.read_text(encoding="utf-8")
        self.assertEqual(out, text)
        self.assertIn("| Tổng | 30 |", text)
        self.assertTrue(text.startswith(report.render(self.analyze()) + "\n## Báo cáo 3"))
        for secret in ("secret-uuid", "user@example.com", "noi dung bi mat", "abcdefgh-", self.tmp.name):
            self.assertNotIn(secret, text)
        again, _ = self.cli(target, "--log-dir", self.logs)
        self.assertNotEqual(again, 0)
        self.assertEqual(target.read_text(encoding="utf-8"), text)

    def test_cli_errors_write_nothing(self):
        self.write("s.jsonl", "{hỏng")
        target = self.root / "report.md"
        for log_dir in (self.logs, self.root / "missing"):
            code, _ = self.cli(target, "--log-dir", log_dir)
            self.assertIn("Lỗi:", code)
            self.assertFalse(target.exists())

    def test_default_log_dir_from_cwd_ignores_case(self):
        project = self.root / "My Project"
        project.mkdir()
        config = self.root / "config"
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(project)
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(config)}):
            missing, _ = self.cli("r.md")
            self.assertNotEqual(missing, 0)
            encoded = re.sub(r"[^A-Za-z0-9]", "-", os.getcwd()).upper()
            self.logs = config / "projects" / encoded
            self.write("s.jsonl", req("r1"))
            code, out = self.cli("r.md")
            self.assertEqual(code, 0, out)
            self.assertTrue((project / "r.md").is_file())

    def assert_sums(self, result):
        for parts in (result["kinds"], [v for _, v in result["models"].values()],
                      [v for _, v in result["sessions"].values()]):
            self.assertAlmostEqual(sum(parts), result["total"])

    def test_cost_cache_five_minutes_and_one_hour(self):
        result = self.estimate(req("r1", inp=M, out=M, read=M, w5m=M, w1h=M, model="anthropic/Claude-X[1m]"))
        self.assertEqual([round(v, 6) for v in result["kinds"]], [4, 20, 0.2, 5, 8, 0])
        self.assertAlmostEqual(result["total"], 37.2)
        self.assertEqual(result["firsts"], [result["total"]])
        self.assert_sums(result)

    def test_cost_unknown_cache_type_uses_cache_write(self):
        row = req("r1", inp=0, out=0, read=0, model="claude-x")
        del row["message"]["usage"]["cache_creation"]
        row["message"]["usage"]["cache_creation_input_tokens"] = M
        result = self.estimate(row)
        self.assertEqual((result["total"], result["tokens"][-1]), (5.0, M))
        self.assertIn("1,000,000 token cache ghi không rõ loại", report.render_cost(self.analyze(), PRICES))

    def test_cost_tier_per_request_and_strictly_above(self):
        flat = dict(out=0, w5m=0, w1h=0, read=0, model="claude-tier")
        for tokens, expected in ((100_000, 0.01), (100_001, 0.0500005), (600_000, 5.4)):
            self.assertAlmostEqual(self.estimate(req("r1", inp=tokens, **flat))["total"], expected)
        # [nqdev] hai request dưới ngưỡng cộng lại vượt ngưỡng vẫn tính giá thấp
        result = self.estimate(req("r1", inp=60_000, **flat), req("r2", inp=60_000, **flat))
        self.assertAlmostEqual(result["total"], 0.012)
        # prompt gồm cả cache; giá 1 giờ theo input của bậc đang áp dụng
        result = self.estimate(req("r1", inp=0, out=0, read=50_000, w5m=0, w1h=60_000, model="claude-tier"))
        self.assertAlmostEqual(result["total"], 0.0025 + 0.06)

    def test_cost_other_vendor(self):
        result = self.estimate(req("r1", inp=M, out=M, read=M, w5m=M, w1h=M, model="gemini-x"),
                               req("r2", inp=M, out=M, read=0, w5m=0, w1h=0, model="gpt-x"))
        self.assertEqual([round(v, 6) for v in result["kinds"]], [4, 16, 0, 3, 3, 0])
        self.assertEqual(result["models"], {"gemini-x": [1, 16.0], "gpt-x": [1, 10.0]})
        self.assertAlmostEqual(result["total"], 26)
        self.assert_sums(result)

    def test_cost_without_price_is_listed_not_zeroed(self):
        flat = dict(out=0, w5m=0, w1h=0, read=0, inp=M)
        self.write("a.jsonl", req("r1", model="claude-y", **flat), req("r2", model="claude-x", **flat))
        self.write("b.jsonl", req("r3", model="gpt-y", **flat), req("r4", model="unknown-x", **flat),
                   req("r5", model="gpt-x", inp=1, out=0, read=7, w5m=0, w1h=0))
        data = self.analyze()
        result = report.estimate(data, PRICES)
        self.assertEqual((result["total"], result["count"]), (4.0, 1))
        self.assertEqual(sorted(result["unpriced"]), ["claude-y", "gpt-x", "gpt-y", "unknown-x"])
        self.assertEqual(result["firsts"], [])
        text = report.render_cost(data, PRICES)
        self.assertIn("**Tổng ước tính: $4.00** cho 1 request, **chưa gồm** 4 request (3,000,008 token)", text)
        self.assertIn("| gpt-x | 1 | 1 | 0 | 7 | 0 | 8 |", text)
        self.assertIn("**Không có tổng:** 5 request", report.render_cost(data, {}))

    def test_cost_tier_missing_a_field_does_not_fall_back(self):
        cost = {**BASE, "tiers": [{"input": 1, "tier": {"type": "context", "size": 10}},
                                  {"output": 1, "tier": {"type": "other"}}]}
        result = self.estimate(req("r1", inp=100, model="claude-x"), prices=book(anthropic={"claude-x": cost}))
        self.assertEqual((result["count"], result["unpriced"]["claude-x"]["count"]), (0, 1))

    def test_cost_bad_price_data(self):
        row = req("r1", inp=M, out=0, read=0, w5m=0, w1h=0, model="claude-x")
        free = self.estimate(row, prices=book(anthropic={"claude-x": {"input": 0}}))
        self.assertEqual((free["total"], free["count"]), (0.0, 1))
        for cost in (None, [], {"input": True}, {"input": -1}, {"input": float("nan")}, {"input": "4"},
                     {"input": 10 ** 400}, {**BASE, "tiers": {}}, {**BASE, "tiers": [1]},
                     {**BASE, "tiers": [{"tier": {"type": "context"}}]}):
            self.assertEqual(self.estimate(row, prices=book(anthropic={"claude-x": cost}))["count"], 0, cost)
        for prices in ({"anthropic": []}, {"anthropic": {"models": []}}, {"anthropic": {"models": {"claude-x": 1}}}):
            self.assertEqual(self.estimate(row, prices=prices)["count"], 0, prices)

    def test_usd_keeps_small_values_visible(self):
        self.assertEqual([report.usd(v) for v in (1234.5, 0.0123, 0.005, 0.000123, 0)],
                         ["$1,234.50", "$0.01", "$0.0050", "$0.00012", "$0.00"])

    def test_no_network_still_writes_token_report(self):
        self.write("s.jsonl", req("r1"))
        failure = urllib.error.URLError("proxy http://user:pw@proxy.invalid")
        target = self.root / "r.md"
        with mock.patch.object(report.urllib.request, "urlopen", side_effect=failure), \
                mock.patch.object(report, "fetch_prices", FETCH):
            code, out = self.cli(target, "--log-dir", self.logs)
        self.assertEqual(code, 0, out)
        self.assertTrue(out.startswith(report.render(self.analyze()) + "\n"))
        self.assertIn("Không lấy được giá từ https://models.dev/api.json (URLError).", out)
        self.assertNotIn("proxy", out)

    def test_fetch_rejects_bad_body(self):
        for body, reason in ((b"<html>", "JSONDecodeError"), (b"[]", "dữ liệu sai cấu trúc"),
                             (b"{}", "dữ liệu sai cấu trúc"),
                             (b'{"error": {"message": "x"}}', "dữ liệu sai cấu trúc")):
            with mock.patch.object(report.urllib.request, "urlopen", return_value=io.BytesIO(body)):
                self.assertEqual(FETCH(), (None, reason))
        good = json.dumps(PRICES).encode()
        with mock.patch.object(report.urllib.request, "urlopen", return_value=io.BytesIO(good)):
            self.assertEqual(FETCH(), (PRICES, None))

if __name__ == "__main__":
    unittest.main()
