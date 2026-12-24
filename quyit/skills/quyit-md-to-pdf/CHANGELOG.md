# Changelog — quyit-md-to-pdf

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.0.2] — 2026-12-24

### Changed
- Frontmatter `argument-hint` dùng placeholder viết HOA thay cho `<...>` theo quy tắc argument-hint.

## [1.0.1] — 2026-12-23

### Changed
- Viết lại `description`: câu kích hoạt lên đầu, liệt kê tham số/lệnh, phần "khác/không dùng" ở cuối.

## [1.0.0] — 2026-12-03

### Added
- Skill chuyển Markdown thành PDF A4: `scripts/md2html.py` (stdlib) + Edge/Chrome/Chromium headless.
- CSS ngắt trang: đề mục và câu dẫn đi cùng nội dung ngay sau; bảng, code, blockquote, khung ảnh không bị cắt giữa chừng.
- Placeholder `<!-- SCREENSHOT: ... | Gợi ý: ... -->` thành khung nét đứt.
- `scripts/check_pages.py` (PyMuPDF, tùy chọn) in dòng đầu/cuối từng trang và báo đề mục/câu dẫn đứng cuối trang.
