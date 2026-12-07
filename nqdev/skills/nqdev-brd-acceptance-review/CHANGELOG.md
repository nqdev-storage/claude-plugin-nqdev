# Changelog — nqdev-brd-acceptance-review

Định dạng theo [Keep a Changelog](https://keepachangelog.com/), phiên bản theo Semantic Versioning.

## [1.1.0] — 2026-12-07

### Changed
- `SKILL.md`, `references/agent-scope.md`, `references/static-probes.md` và phần hướng dẫn của `references/report-template.md` viết lại bằng tiếng Anh để giảm token khi nạp skill; nội dung, quy tắc và hành vi không đổi. `references/criteria-v3.md` (toàn văn tiêu chí gốc, trích theo số mục) và thân khuôn báo cáo giữ tiếng Việt; nhãn kết quả (Đạt, Không đạt, Có xử lý...) giữ tiếng Việt; cụm trigger tiếng Việt trong `description` giữ nguyên.

## [1.0.0] — 2026-12-01

### Added
- Skill mới: review nghiệm thu code so với BRD/PRD theo bộ tiêu chí "Review dự án theo BRD v3.0", ghi báo cáo markdown vào `docs/brd-review/`.
- `references/criteria-v3.md` (toàn văn tiêu chí), `agent-scope.md` (phần agent kiểm được và phần cần người), `static-probes.md` (P1–P8 kiểm tĩnh), `report-template.md` (báo cáo 5 phần).
- Chế độ re-review (`--rereview`) theo Mục 10.1.
