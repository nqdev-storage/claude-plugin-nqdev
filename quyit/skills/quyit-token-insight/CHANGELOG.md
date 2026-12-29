# Changelog — quyit-token-insight

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.1.0] — 2026-12-29

### Added
- Báo cáo 3: chi phí ước tính (USD) theo giá công khai ở models.dev, gồm tổng, theo model, theo loại token, 10 session tốn tiền nhất, trung vị khi mở session mới và danh sách phần không có giá. Tính theo từng request, có bậc giá theo độ dài prompt và cache 1 giờ.

### Changed
- Script cần mạng để lấy giá; mất mạng thì vẫn xuất báo cáo token. Số liệu báo cáo 1 và 2 không đổi.
- Test CLI chạy trong tiến trình, thay hàm lấy giá để không ra mạng.

### Fixed
- Tên model dạng Bedrock ARN không còn đưa AWS account ID vào báo cáo.

## [1.0.0] — 2026-12-29

### Added
- Skill báo cáo token của project Claude Code đang mở: hiệu quả token (theo model, session chính/subagent, 10 session tốn nhất, cache hit) và token khi mở session mới, khi đổi tài khoản giữa session.
- `scripts/token_report.py` (stdlib): đọc log JSONL đệ quy, khử trùng theo `requestId`, ghi Markdown không chứa nội dung hội thoại hay `accountUuid`.
- `scripts/test_token_report.py`: unittest với log giả lập.
