# Changelog — nqdev-merge-request-writer

Các phiên bản trước (tới 1.0.1) chưa có file này; xem mục "Lịch sử thay đổi" trong [nqdev/README.md](../../README.md).

## [1.3.0] — 2026-12-29

### Changed
- Không truyền `--base` thì dùng `git.default_branch` trong `.claude/dev.local.json` hoặc `.claude/dev.local.jsonc`, theo mẫu mới của `nqdev-init-agents` 1.21.0. File chưa có `default_branch` thì vẫn đọc tên cũ `git.base_dev_branch`.

## [1.2.1] — 2026-12-29

### Fixed
- Luôn trả lời bằng tiếng Việt, kể cả khi repo viết commit bằng tiếng Anh. Commit message và tiêu đề MR vẫn theo ngôn ngữ của lịch sử commit; thân mô tả MR viết tiếng Việt, trừ khi template MR hoặc quy ước của repo yêu cầu ngôn ngữ khác.

## [1.2.0] — 2026-12-29

### Added
- Không truyền `--base` thì dùng `git.base_dev_branch` trong `.claude/dev.local.json` hoặc `.claude/dev.local.jsonc`, nếu nhánh đó tồn tại; không thì dò nhánh mặc định như trước.
- Chế độ `mr` nêu nhánh gốc đã dùng và lấy từ đâu.

## [1.1.2] — 2026-12-24

### Added
- Frontmatter có `argument-hint` liệt kê tham số và flag, hiện trong gợi ý autocomplete của Claude Code.

## [1.1.1] — 2026-12-23

### Changed
- Viết lại `description`: câu kích hoạt lên đầu, liệt kê flag, `Not for` ở cuối (478 → 644 ký tự).

## [1.1.0] — 2026-12-07

### Changed
- `SKILL.md` viết lại bằng tiếng Anh để giảm token khi nạp skill; nội dung, quy tắc và hành vi không đổi. Nhãn và tiêu đề trong output vẫn tiếng Việt, cụm trigger tiếng Việt trong `description` giữ nguyên. README và CHANGELOG vẫn tiếng Việt.

## [1.0.2] - 2026-11-19

### Changed
- Ví dụ dùng tên plan theo quy ước mới `plans/<stt>-<YYYY-MM-DD>-<slug>.md` (`plans/001-2026-11-17-refund-flow-planning.md`).
