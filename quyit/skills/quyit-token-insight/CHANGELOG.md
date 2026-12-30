# Changelog — quyit-token-insight

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.1.2] — 2026-12-30

### Changed
- Viết lại vài chuỗi nhiều dòng và lệnh import theo cảnh báo Code quality của GitHub. Nội dung báo cáo không đổi.

## [1.1.1] — 2026-12-29

### Fixed
- Báo cáo 2 bỏ sót lần đổi tài khoản khi Claude Code mở lại session ở file log mới dạng fork (lỗi có từ 1.0.0). Nay so request gốc cuối cùng với request đầu tiên sau khi fork.

### Added
- Bảng đối chứng "Mở lại session, không đổi tài khoản" và cảnh báo rằng việc mở lại session cũng có thể làm mất cache.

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
