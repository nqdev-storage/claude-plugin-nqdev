# Changelog

## 1.2.0 - 2026-12-25

- Đổi tên skill từ `quyit-design-theme-vihat-mkt-an-sms` thành `nqdev-theme-vihat-mkt-an-sms` theo quy ước mới của plugin `design` (`nqdev-theme-<tên theme>`); lệnh gọi thẳng đổi thành `/design:nqdev-theme-vihat-mkt-an-sms`.

## 1.1.0 - 2026-12-24

- Thêm mục "Gọi trực tiếp": có `docs/prototype/` thì ghi `.theme.json` (không ghi đè theme khác), không có thì gợi ý lệnh `/nqdev:nqdev-design-to-artifact`.
- Bỏ `argument-hint` (skill không nhận tham số), thêm `Write` vào `allowed-tools`.

## 1.0.1 - 2026-12-24

- Bỏ comment YAML trong frontmatter `SKILL.md`: Claude Code đọc nhầm dòng comment làm description.
- Ghi đủ tên skill `/nqdev:nqdev-design-to-artifact` thay cho "design-to-artifact".

## 1.0.0 - 2026-12-24

- Bản đầu: token (`assets/tokens.css`), mẫu `.theme.json`, quy chuẩn component và 8 khối System Design, trích từ CSS site marketing gốc.
