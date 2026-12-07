# Changelog — nqdev-code-review

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.1.0] — 2026-12-07

### Changed
- `SKILL.md` viết lại bằng tiếng Anh để giảm token khi nạp skill; nội dung, quy tắc và hành vi không đổi. Nhãn và tiêu đề trong output vẫn tiếng Việt, cụm trigger tiếng Việt trong `description` giữ nguyên. README và CHANGELOG vẫn tiếng Việt.

## [1.0.2] — 2026-12-01

### Changed
- `description` và README nêu thêm trường hợp không dùng: nghiệm thu tính năng theo BRD/PRD → `nqdev-brd-acceptance-review`.

### Added
- `CHANGELOG.md` (lịch sử 1.0.0, 1.0.1 ghi lại từ git).

## [1.0.1] — 2026-11-17

### Fixed
- Sửa theo đợt review trước khi phát hành plugin 1.1.0.

## [1.0.0] — 2026-11-17

### Added
- Skill review diff, merge request hoặc nhóm file theo 4 trục: đúng đắn, bảo mật, hiệu năng, quy tắc và yêu cầu (đối chiếu mã BR/AC trong `docs/brd`).
