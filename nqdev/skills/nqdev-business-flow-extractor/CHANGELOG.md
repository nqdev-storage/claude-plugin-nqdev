# Changelog — nqdev-business-flow-extractor

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning. Các phiên bản trước xem mục "Lịch sử thay đổi" trong [nqdev/README.md](../../README.md).

## [1.2.2] — 2026-12-24

### Changed
- Frontmatter `argument-hint` dùng placeholder viết HOA thay cho `<...>` theo quy tắc argument-hint.

## [1.2.1] — 2026-12-23

### Changed
- Viết lại `description`: câu kích hoạt lên đầu, liệt kê flag, `Not for` ở cuối (408 → 618 ký tự).

## [1.2.0] — 2026-12-07

### Changed
- `SKILL.md`, `references/edge-cases.md`, `references/stack-hints.md` và phần hướng dẫn của `references/output-template.md` (khuôn tài liệu giữ tiếng Việt) viết lại bằng tiếng Anh để giảm token khi nạp skill; nội dung, quy tắc và hành vi không đổi. Nhãn, tiêu đề và khuôn trong output vẫn tiếng Việt, cụm trigger tiếng Việt trong `description` giữ nguyên. README, EXAMPLES và CHANGELOG vẫn tiếng Việt.
- Thêm dòng cuối `SKILL.md`: tài liệu và câu trả lời viết theo ngôn ngữ người dùng (mặc định tiếng Việt).
