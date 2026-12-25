# Changelog — quyit-plan-to-goal

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.1.1] — 2026-12-25

### Changed
- `argument-hint` dùng placeholder viết HOA (`[--run] [plans/FILE.md]`); định dạng lại description và danh sách bước, không đổi hành vi.

## [1.1.0] — 2026-12-24

### Added
- Tham số `--run`: sau khi kiểm tra plan, thực hiện plan ngay trong phiên hiện tại theo nội dung mẫu thay vì in lệnh `/goal`. Không có Stop hook như `/goal` thật; phiên dừng giữa chừng thì gọi lại với `--run` (tiếp từ bảng Tiến độ).

### Changed
- Chỉ gọi tường minh: thêm `disable-model-invocation: true` và `allow_implicit_invocation: false` (vì `--run` có side effect).
- Description bỏ cụm "không ghi file", mô tả đúng hai chế độ.

## [1.0.0] — 2026-12-24

### Added
- Skill kiểm tra plan trong `plans/` (tồn tại, có bảng Tiến độ, `status` approved/in_progress) rồi in lệnh `/goal` theo mẫu `templates/goal-prompt.md` để người dùng dán.
- Không truyền đường dẫn: liệt kê plan `approved`/`in_progress` để chọn.
