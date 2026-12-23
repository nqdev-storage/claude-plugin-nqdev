# quyit

Plugin Claude Code của QuyIT, nằm trong marketplace `nqdev-marketplace`. Hiện có 1 skill, 0 command, 0 agent.

## Skill

| Skill | Mô tả | Cách gọi |
|---|---|---|
| `quyit-md-to-pdf` | Chuyển một file Markdown thành PDF A4 gọn, không ngắt trang vô lý (đề mục và câu dẫn luôn cùng trang với nội dung ngay sau). Không dùng để sửa nội dung Markdown hay chuyển sang docx/html. | `/quyit-md-to-pdf <file.md> [file.pdf]` |

`quyit-md-to-pdf` (1.0.1):
- Tham số: `.md` bắt buộc; `.pdf` tùy chọn (mặc định cùng thư mục, cùng tên với `.md`).
- Yêu cầu: Python 3 và một trình duyệt Edge, Chrome hoặc Chromium (chạy headless); không cần pandoc.
- `scripts/check_pages.py` kiểm tra ngắt trang cần PyMuPDF, là tùy chọn, không tự cài.
- Chỉ chạy tường minh (`disable-model-invocation: true`) vì ghi file PDF và chạy trình duyệt.

## Cấu trúc

| Đường dẫn | Vai trò |
|---|---|
| `.claude-plugin/plugin.json` | Manifest plugin |
| `.claude-plugin/icon.png`, `icon.svg` | Icon 1024×1024 cho listing; PNG render từ SVG, sửa SVG rồi render lại |
| `skills/<tên>/SKILL.md` | Mỗi skill một thư mục, plugin tự nhận |
| `commands/*.md` | Slash command |
| `agents/*.md` | Subagent |

## Quy ước skill

- Tên `quyit-<tên>`: kebab-case, chỉ chữ thường và dấu gạch ngang, không có chữ số.
- `name` trong frontmatter trùng tên thư mục.
- Metadata theo [.claude/rules/skill-authoring.md](../.claude/rules/skill-authoring.md), riêng tiền tố tên là `quyit-` thay cho `nqdev-`.

## Cài thử từ bản local

```bash
claude plugin marketplace add ./
claude plugin install quyit@nqdev-marketplace
```

Sau mỗi lần sửa chạy `/reload-plugins`.

## Lịch sử thay đổi

| Ngày | Thay đổi |
|---|---|
| 2026-12-23 | Plugin v1.0.1 (marketplace 3.8.1): `quyit-md-to-pdf` 1.0.1, viết lại `description` (câu kích hoạt lên đầu, liệt kê tham số). |
| 2026-12-03 | Plugin v1.0.0 (chưa phát hành): thêm skill `quyit-md-to-pdf` 1.0.0. Hiện có 1 skill, 0 command, 0 agent. |
