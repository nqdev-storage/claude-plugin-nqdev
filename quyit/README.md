# quyit

Plugin Claude Code của QuyIT, nằm trong marketplace `nqdev-marketplace`. Hiện có 3 skill, 0 command, 0 agent.

## Skill

| Skill | Mô tả | Cách gọi |
|---|---|---|
| `quyit-md-to-pdf` | Chuyển một file Markdown thành PDF A4 gọn, không ngắt trang vô lý (đề mục và câu dẫn luôn cùng trang với nội dung ngay sau). Không dùng để sửa nội dung Markdown hay chuyển sang docx/html. | `/quyit-md-to-pdf <file.md> [file.pdf]` |
| `quyit-plan-to-goal` | Kiểm tra plan trong `plans/` (do `nqdev-write-plan` tạo) rồi in lệnh `/goal` theo mẫu cố định để người dùng tự dán (không tự chạy `/goal`); thêm `--run` thì thực hiện plan ngay trong phiên hiện tại theo nội dung mẫu. Không dùng để viết/cập nhật plan (`nqdev-write-plan`) hay điều phối từng bước có duyệt (`nqdev-task-flow`). | `/quyit-plan-to-goal [plans/<file>.md] [--run]` |
| `quyit-token-insight` | Đọc log Claude Code của project đang mở, xuất báo cáo Markdown vào `draft/`: hiệu quả token đã dùng; token khi mở session mới và khi đổi tài khoản giữa session; chi phí USD ước tính theo giá models.dev. Không dùng để xem hoá đơn, gộp nhiều project hay lọc theo ngày. | `/quyit-token-insight` |

`quyit-md-to-pdf` (1.0.2):
- Tham số: `.md` bắt buộc; `.pdf` tùy chọn (mặc định cùng thư mục, cùng tên với `.md`).
- Yêu cầu: Python 3 và một trình duyệt Edge, Chrome hoặc Chromium (chạy headless); không cần pandoc.
- `scripts/check_pages.py` kiểm tra ngắt trang cần PyMuPDF, là tùy chọn, không tự cài.
- Chỉ chạy tường minh (`disable-model-invocation: true`) vì ghi file PDF và chạy trình duyệt.

`quyit-plan-to-goal` (1.2.1):
- Tham số: đường dẫn plan (tùy chọn); bỏ trống thì liệt kê plan `approved`/`in_progress` trong `plans/` để chọn.
- `--run`: kiểm tra plan xong thực hiện plan ngay trong phiên hiện tại theo nội dung mẫu. Không gọi `/goal` thật nên không có Stop hook giữ phiên; dừng giữa chừng thì gọi lại với `--run`.
- Công cụ: chế độ mặc định chỉ đọc; `--run` sửa file theo plan. Mẫu lệnh nằm ở `templates/goal-prompt.md`.
- Sau khi dán lệnh: `/goal` để xem goal hiện tại, `/goal clear` để hủy. Skill in kèm hướng dẫn này ở chế độ mặc định.
- Chỉ chạy tường minh (`disable-model-invocation: true`).

`quyit-token-insight` (1.1.2):
- Không có tham số. Chạy ở thư mục gốc của project cần xem.
- Yêu cầu: Python 3.8 trở lên và log Claude Code của project trên máy đang dùng (`~/.claude/projects/`, hoặc theo `CLAUDE_CONFIG_DIR`).
- Chi phí USD ước tính theo giá công khai ở [models.dev](https://models.dev/) (model Claude dùng giá Claude API), cần mạng; không có mạng thì vẫn có báo cáo token. Đây không phải hoá đơn.
- Script chỉ đọc log, tải file giá về (không gửi gì từ log) và tự tính mọi con số; báo cáo không chứa nội dung hội thoại, email hay ID tài khoản.
- Báo cáo ghi vào `draft/token-report-YYYY-MM-DD.md`, không ghi đè file đã có.
- Giới hạn: chỉ tính được phần log còn lại trên máy; file log gốc đã bị xoá thì không tính được lần đổi tài khoản đó. Số đo khi đổi tài khoản chưa đủ để kết luận đổi tài khoản làm mất cache.
- Chỉ chạy tường minh (`disable-model-invocation: true`) vì ghi file.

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
| 2026-12-31 | Plugin v1.5.1 (marketplace 3.21.1): `quyit-plan-to-goal` 1.2.1 luôn trả lời bằng tiếng Việt, kể cả khi plan hoặc phiên dùng ngôn ngữ khác. Hiện có 3 skill, 0 command, 0 agent. |
| 2026-12-31 | Plugin v1.5.0 (marketplace 3.21.0): `quyit-plan-to-goal` 1.2.0, chế độ mặc định in thêm hướng dẫn xem (`/goal`) và hủy (`/goal clear`) goal sau khối lệnh. Hiện có 3 skill, 0 command, 0 agent. |
| 2026-12-30 | Plugin v1.4.2 (marketplace 3.20.1): `quyit-token-insight` 1.1.2, viết lại vài chuỗi nhiều dòng và lệnh import theo cảnh báo Code quality của GitHub, nội dung báo cáo không đổi. Hiện có 3 skill, 0 command, 0 agent. |
| 2026-12-29 | Plugin v1.4.1 (marketplace 3.18.1): `quyit-token-insight` 1.1.1 sửa lỗi báo cáo bỏ sót lần đổi tài khoản khi Claude Code mở lại session ở file log mới, thêm bảng đối chứng các lần mở lại không đổi tài khoản. Hiện có 3 skill, 0 command, 0 agent. |
| 2026-12-29 | Plugin v1.4.0 (marketplace 3.18.0): `quyit-token-insight` 1.1.0 thêm báo cáo chi phí USD ước tính theo giá models.dev (cần mạng; mất mạng vẫn có báo cáo token), và không đưa AWS account ID vào báo cáo. Hiện có 3 skill, 0 command, 0 agent. |
| 2026-12-29 | Plugin v1.3.0 (marketplace 3.17.0): thêm skill `quyit-token-insight` 1.0.0, báo cáo hiệu quả token của project và token tiêu hao khi mở session mới, khi đổi tài khoản giữa session. Hiện có 3 skill, 0 command, 0 agent. |
| 2026-12-25 | Plugin v1.2.1 (marketplace 3.12.0): `quyit-plan-to-goal` 1.1.1, `argument-hint` dùng placeholder viết HOA, định dạng lại SKILL.md. Hiện có 2 skill, 0 command, 0 agent. |
| 2026-12-24 | Plugin v1.2.0 (marketplace 3.11.0): `quyit-plan-to-goal` 1.1.0 thêm `--run` (kiểm tra plan rồi làm theo mẫu ngay trong phiên, không in lệnh; skill chỉ chạy khi gọi rõ); `quyit-md-to-pdf` 1.0.2, `argument-hint` dùng placeholder viết HOA. Hiện có 2 skill, 0 command, 0 agent. |
| 2026-12-24 | Plugin v1.1.0 (marketplace 3.9.0): thêm skill `quyit-plan-to-goal` 1.0.0, kiểm tra plan trong `plans/` rồi in lệnh `/goal` theo mẫu cố định để người dùng tự dán; chỉ đọc. Hiện có 2 skill, 0 command, 0 agent. |
| 2026-12-23 | Plugin v1.0.1 (marketplace 3.8.1): `quyit-md-to-pdf` 1.0.1, viết lại `description` (câu kích hoạt lên đầu, liệt kê tham số). |
| 2026-12-03 | Plugin v1.0.0 (chưa phát hành): thêm skill `quyit-md-to-pdf` 1.0.0. Hiện có 1 skill, 0 command, 0 agent. |
