import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

# [nqdev] không để __pycache__ rơi vào thư mục skill
sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve().parent / "token_report.py"
spec = importlib.util.spec_from_file_location("token_report", SCRIPT)
report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report)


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

    def write(self, name, *rows):
        path = self.logs / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join((r if isinstance(r, str) else json.dumps(r)) + "\n" for r in rows),
                        encoding="utf-8")

    def analyze(self):
        return report.analyze(self.logs)

    def cli(self, *args, **kwargs):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *map(str, args)],
                              capture_output=True, encoding="utf-8", **kwargs)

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
        self.assertEqual(data["switches"], [])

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

    def test_zero_denominator(self):
        self.write("s.jsonl", req("r1", inp=0, read=0, w5m=0, w1h=0))
        self.assertEqual(report.hit(self.analyze()["all"]), "không có dữ liệu")

    def test_cli_writes_private_report_and_never_overwrites(self):
        self.write("abcdefgh-1234.jsonl", owner("secret-uuid-one"), req("r1"),
                   owner("secret-uuid-two"), req("r2", 1))
        target = self.root / "draft" / "report.md"
        result = self.cli(target, "--log-dir", self.logs)
        self.assertEqual(result.returncode, 0, result.stderr)
        text = target.read_text(encoding="utf-8")
        self.assertEqual(result.stdout, text)
        self.assertIn("| Tổng | 30 |", text)
        for secret in ("secret-uuid", "user@example.com", "noi dung bi mat", "abcdefgh-", self.tmp.name):
            self.assertNotIn(secret, text)
        again = self.cli(target, "--log-dir", self.logs)
        self.assertNotEqual(again.returncode, 0)
        self.assertEqual(target.read_text(encoding="utf-8"), text)

    def test_cli_errors_write_nothing(self):
        self.write("s.jsonl", "{hỏng")
        target = self.root / "report.md"
        for log_dir in (self.logs, self.root / "missing"):
            result = self.cli(target, "--log-dir", log_dir)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Lỗi:", result.stderr)
            self.assertFalse(target.exists())

    def test_default_log_dir_from_cwd_ignores_case(self):
        project = self.root / "My Project"
        project.mkdir()
        config = self.root / "config"
        env = {**os.environ, "CLAUDE_CONFIG_DIR": str(config)}
        missing = self.cli("r.md", cwd=project, env=env)
        self.assertNotEqual(missing.returncode, 0)
        encoded = re.sub(r"[^A-Za-z0-9]", "-", str(project.resolve())).upper()
        self.logs = config / "projects" / encoded
        self.write("s.jsonl", req("r1"))
        result = self.cli("r.md", cwd=project, env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((project / "r.md").is_file())


if __name__ == "__main__":
    unittest.main()
