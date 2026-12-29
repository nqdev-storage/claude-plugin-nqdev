# Changelog — quyit-token-insight

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.0.0] — 2026-12-29

### Added
- Skill báo cáo token của project Claude Code đang mở: hiệu quả token (theo model, session chính/subagent, 10 session tốn nhất, cache hit) và token khi mở session mới, khi đổi tài khoản giữa session.
- `scripts/token_report.py` (stdlib): đọc log JSONL đệ quy, khử trùng theo `requestId`, ghi Markdown không chứa nội dung hội thoại hay `accountUuid`.
- `scripts/test_token_report.py`: unittest với log giả lập.
