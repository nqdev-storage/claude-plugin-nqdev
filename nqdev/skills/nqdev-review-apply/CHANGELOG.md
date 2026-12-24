# Changelog — nqdev-review-apply

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.0.2] — 2026-12-24

### Added
- Frontmatter có `argument-hint` liệt kê tham số và flag, hiện trong gợi ý autocomplete của Claude Code.

## [1.0.1] — 2026-12-23

### Changed
- Viết lại `description`: câu kích hoạt lên đầu, liệt kê flag, `Not for` ở cuối (527 → 704 ký tự).

## [1.0.0] — 2026-12-10

### Added
- Skill thực hiện hành động sau review của `nqdev-code-review`: `--comment` đăng finding lên PR bằng `gh`, `--fix` áp dụng sửa vào working tree. Có `--only`, `--ids`; luôn xác nhận trước khi ghi, không commit/push, không chạy SQL.
- `agents/openai.yaml`: chỉ chạy khi gọi rõ (`allow_implicit_invocation: false`).
