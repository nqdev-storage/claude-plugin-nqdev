# Changelog — nqdev-brd-acceptance-review

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.1.2] — 2026-12-24

### Changed
- Frontmatter `argument-hint` dùng placeholder viết HOA thay cho `<...>` theo quy tắc argument-hint.

## [1.1.1] — 2026-12-23

### Changed
- Viết lại `description`: câu kích hoạt lên đầu, liệt kê flag, `Not for` ở cuối (791 → 907 ký tự).

## [1.1.0] — 2026-12-07

### Changed
- `SKILL.md`, `references/agent-scope.md`, `references/static-probes.md` và phần hướng dẫn của `references/report-template.md` viết lại bằng tiếng Anh để giảm token khi nạp skill; nội dung, quy tắc và hành vi không đổi. `references/criteria-v3.md` (toàn văn tiêu chí gốc, trích theo số mục) và thân khuôn báo cáo giữ tiếng Việt; nhãn kết quả (Đạt, Không đạt, Có xử lý...) giữ tiếng Việt; cụm trigger tiếng Việt trong `description` giữ nguyên.

## [1.0.0] — 2026-12-01

### Added
- Skill mới: review nghiệm thu code so với BRD/PRD theo bộ tiêu chí "Review dự án theo BRD v3.0", ghi báo cáo markdown vào `docs/brd-review/`.
- `references/criteria-v3.md` (toàn văn tiêu chí), `agent-scope.md` (phần agent kiểm được và phần cần người), `static-probes.md` (P1–P8 kiểm tĩnh), `report-template.md` (báo cáo 5 phần).
- Chế độ re-review (`--rereview`) theo Mục 10.1.
