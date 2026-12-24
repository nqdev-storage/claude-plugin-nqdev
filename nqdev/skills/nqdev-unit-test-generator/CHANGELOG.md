# Changelog — nqdev-unit-test-generator

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.1.2] — 2026-12-24

### Changed
- Frontmatter `argument-hint` dùng placeholder viết HOA thay cho `<...>` theo quy tắc argument-hint.

## [1.1.1] — 2026-12-23

### Changed
- Viết lại `description`: câu kích hoạt lên đầu, liệt kê flag, `Not for` ở cuối (453 → 696 ký tự).

## [1.1.0] — 2026-12-07

### Changed
- `SKILL.md` và comment trong `agents/openai.yaml` viết lại bằng tiếng Anh để giảm token khi nạp skill; nội dung, quy tắc và hành vi không đổi. Nhãn và tiêu đề trong output vẫn tiếng Việt, cụm trigger tiếng Việt trong `description` giữ nguyên. README và CHANGELOG vẫn tiếng Việt.

## [1.0.0] — 2026-11-18

### Added
- Đưa skill vào plugin `nqdev`; chuẩn hoá frontmatter theo quy ước skill của repo (license, compatibility, version, author, ngày tạo/cập nhật, khối `metadata`, `argument-hint`).
- `disable-model-invocation: true` và `agents/openai.yaml` (`allow_implicit_invocation: false`): skill ghi file test nên chỉ chạy khi người dùng gọi rõ.
