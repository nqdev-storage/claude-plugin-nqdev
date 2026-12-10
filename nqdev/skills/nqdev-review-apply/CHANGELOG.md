# Changelog — nqdev-review-apply

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.0.0] — 2026-12-10

### Added
- Skill thực hiện hành động sau review của `nqdev-code-review`: `--comment` đăng finding lên PR bằng `gh`, `--fix` áp dụng sửa vào working tree. Có `--only`, `--ids`; luôn xác nhận trước khi ghi, không commit/push, không chạy SQL.
- `agents/openai.yaml`: chỉ chạy khi gọi rõ (`allow_implicit_invocation: false`).
