# Changelog — nqdev-feature-implementer

Các phiên bản trước (tới 1.1.0) chưa có file này; xem mục "Lịch sử thay đổi" trong [nqdev/README.md](../../README.md).

## [1.2.2] — 2026-12-24

### Added
- Frontmatter có `argument-hint` liệt kê tham số và flag, hiện trong gợi ý autocomplete của Claude Code.

## [1.2.1] — 2026-12-23

### Changed
- Viết lại `description`: câu kích hoạt lên đầu, liệt kê flag, `Not for` ở cuối (436 → 586 ký tự).

## [1.2.0] — 2026-12-07

### Changed
- `SKILL.md` và comment trong `agents/openai.yaml` viết lại bằng tiếng Anh để giảm token khi nạp skill; nội dung, quy tắc và hành vi không đổi. Nhãn và tiêu đề trong output vẫn tiếng Việt, cụm trigger tiếng Việt trong `description` giữ nguyên. README và CHANGELOG vẫn tiếng Việt.

## [1.1.1] - 2026-11-19

### Changed
- Ví dụ lệnh dùng tên plan theo quy ước mới `plans/<stt>-<YYYY-MM-DD>-<slug>.md` (`plans/001-2026-11-17-refund-flow-planning.md`).
