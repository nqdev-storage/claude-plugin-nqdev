# design

Plugin Claude Code của QuyIT chứa các theme thiết kế cho `/nqdev:nqdev-design-to-artifact`, nằm trong marketplace `nqdev-marketplace`. Hiện có 2 skill, 0 command, 0 agent.

## Skill

| Skill | Mô tả | Cách gọi |
|---|---|---|
| `quyit-design-theme-colorlib-adminator` | Theme `colorlib-adminator`: design token cho chế độ sáng và tối (xanh dương #2563eb, nền slate, font Inter + Inter Tight + JetBrains Mono), quy chuẩn component admin dashboard (sidebar, topbar, KPI card, bảng, form, alert, modal) và mẫu `.theme.json`. | `/nqdev:nqdev-design-to-artifact --themes=colorlib-adminator`, hoặc `/quyit-design-theme-colorlib-adminator` |
| `quyit-design-theme-vihat-mkt-an-sms` | Theme `vihat-mkt-an-sms`: design token (xanh lá + navy, font Be Vietnam Pro, bo góc, khoảng cách, chuyển động), quy chuẩn component và mẫu `.theme.json` trích từ site marketing gốc. | `/nqdev:nqdev-design-to-artifact --themes=vihat-mkt-an-sms`, hoặc `/quyit-design-theme-vihat-mkt-an-sms` |

- Cần cài plugin `nqdev` để dùng `/nqdev:nqdev-design-to-artifact`. Skill theme tự chứa: token, component và mẫu `.theme.json` nằm trong thư mục skill.
- Gọi thẳng skill theme (không qua `nqdev-design-to-artifact`) chỉ ghi `docs/prototype/.theme.json` khi dự án đã có `docs/prototype/`, không ghi đè theme khác đang lưu.

## Cấu trúc

| Đường dẫn | Vai trò |
|---|---|
| `.claude-plugin/plugin.json` | Manifest plugin |
| `.claude-plugin/icon.png`, `icon.svg` | Icon 1024×1024 cho listing; PNG render từ SVG, sửa SVG rồi render lại |
| `skills/<tên>/SKILL.md` | Mỗi skill một thư mục, plugin tự nhận |
| `commands/*.md` | Slash command |
| `agents/*.md` | Subagent |

## Quy ước skill

- Tên `quyit-design-theme-<tên theme>`: kebab-case, chỉ chữ thường và dấu gạch ngang, không có chữ số.
- `name` trong frontmatter trùng tên thư mục.
- Metadata theo [.claude/rules/skill-authoring.md](../.claude/rules/skill-authoring.md), riêng tiền tố tên là `quyit-` thay cho `nqdev-`.

## Cài thử từ bản local

```bash
claude plugin marketplace add ./
claude plugin install design@nqdev-marketplace
```

Sau mỗi lần sửa chạy `/reload-plugins`.

## Lịch sử thay đổi

| Ngày | Thay đổi |
|---|---|
| 2026-12-25 | Plugin v1.0.0 (marketplace 3.12.0): thêm khai báo plugin cho 2 skill `quyit-design-theme-colorlib-adminator` 1.0.0 và `quyit-design-theme-vihat-mkt-an-sms` 1.1.0. Hiện có 2 skill, 0 command, 0 agent. |
