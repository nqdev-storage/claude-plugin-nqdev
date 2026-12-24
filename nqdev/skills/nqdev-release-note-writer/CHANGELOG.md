# Changelog — nqdev-release-note-writer

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning. Các phiên bản trước xem mục "Lịch sử thay đổi" trong [nqdev/README.md](../../README.md).

## [1.1.3] — 2026-12-24

### Changed
- `description` liệt kê thêm `--from`/`--to` (khoảng commit, mặc định tag mới nhất..HEAD), khớp với body và `argument-hint`.

## [1.1.2] — 2026-12-24

### Added
- Frontmatter có `argument-hint` liệt kê tham số và flag, hiện trong gợi ý autocomplete của Claude Code.

## [1.1.1] — 2026-12-23

### Changed
- Viết lại `description`: câu kích hoạt lên đầu, liệt kê flag, `Not for` ở cuối (407 → 662 ký tự).

## [1.1.0] — 2026-12-07

### Changed
- `SKILL.md` viết lại bằng tiếng Anh để giảm token khi nạp skill; nội dung, quy tắc và hành vi không đổi. Nhãn, tiêu đề và khuôn trong output vẫn tiếng Việt, cụm trigger tiếng Việt trong `description` giữ nguyên. README, EXAMPLES và CHANGELOG vẫn tiếng Việt.
