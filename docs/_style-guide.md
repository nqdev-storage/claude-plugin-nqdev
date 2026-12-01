# Style guide — Tài liệu trong `docs/`

> Cập nhật: 2026-12-01 · Áp dụng cho mọi file Markdown trong `docs/`\
> Đây là nguồn sự thật về văn phong. Muốn đổi quy ước: sửa file này trước, ghi lý do vào "Nhật ký sửa", rồi mới áp dụng cho tài liệu.

## 1. Người đọc từng file

Giọng văn phải khớp người đọc chính của file, không dùng một giọng cho tất cả.

| File | Người đọc chính | Giọng văn |
|---|---|---|
| `huong-dan-cai-dat-va-su-dung.md` | Dev cài và dùng plugin | Hướng dẫn thao tác: câu mệnh lệnh, bước đánh số |
| `gioi-thieu-cac-skill.md` | Dev mới cài, đang chọn skill | Giải thích, xưng "bạn", nêu rõ khi nào dùng và không dùng |
| `huong-dan-nop-plugin.md` | Owner plugin nộp Directory | Quy trình, trung tính, không xưng hô |
| `submit-plugin-directory.md` | Owner đối chiếu form nộp | Bảng đối chiếu, ghi chú ngắn |
| `brd/*.md` | Owner, người duyệt nghiệp vụ, dev module | Đặc tả: "phải", "không", kèm mã BR/AC/UC |
| `_sidebar.md` | Người đọc site | Nhãn menu, 1–4 từ |

## 2. Giọng văn và câu

- Viết tiếng Việt. Giữ nguyên thuật ngữ kỹ thuật, tên lệnh, tên trường, tên sản phẩm — không dịch.
- Xưng "bạn" khi cần chủ ngữ. Còn lại dùng câu mệnh lệnh không chủ ngữ: "Chạy …", "Mở …", "Nhấn **Lưu**".
- Không dùng "chúng tôi". Chỉ dùng "tác giả plugin" khi nói về dữ liệu tác giả thu thập.
- Một câu một ý, tối đa khoảng 25 từ. Câu từ 3 mệnh đề trở lên thì tách thành 2 câu.
- Bỏ từ đệm không mang nghĩa: "hoàn toàn", "thực sự", "rất", "khá", "các bạn", "nhé".
- Nêu hành vi trước, lý do sau. Không mở đầu bằng "Để …" khi bỏ đi câu vẫn đủ nghĩa.
- Không dùng từ mơ hồ cho hành vi kỹ thuật: "đoán", "có thể là", "chắc". Chưa kiểm chứng thì ghi rõ "chưa kiểm lại".

## 3. Tên riêng, mã, nhãn giao diện

| Loại | Dạng chuẩn | Ví dụ |
|---|---|---|
| Skill, slash command, plugin, marketplace, file, cờ, biến môi trường | Code, viết thường đúng như thật | `nqdev-code-review`, `--no-push`, `JIRA_API_TOKEN` |
| Nhãn trên giao diện (nút, tab, menu) | **Đậm**, đúng chữ hiển thị | **Installed**, **Update now** |
| Tên sản phẩm | Viết hoa như nhà cung cấp viết | Claude Code, Claude.ai, Claude Desktop, Codex CLI, Gemini CLI, Docsify, Jira Cloud, Google Sheet, GitHub |
| URL, tên miền | Giữ nguyên chữ thường | https://claude.ai/directory/manage |

- Trong câu văn dùng "Claude.ai", không dùng "claude.ai". Tên miền trong URL giữ nguyên.
- Tên skill và slash command luôn đặt trong code, không in đậm.
- Nhãn giao diện tiếng Anh giữ nguyên tiếng Anh, không dịch chen.
- Tên thư mục, tên nhánh, tên trường JSON cũng đặt trong code.

## 4. Số, ngày, ký hiệu

- Số lượng đếm được viết bằng chữ số Ả Rập: 2 bước, 4 URL, 15 skill, 7 slash command.
- "Một" giữ nguyên khi là mạo từ, không phải số đếm: "một bước", "một lần", "một submission".
- Ngày viết `YYYY-MM-DD`. Phiên bản viết `v2.8.0` trong URL và tag, `2.8.0` khi nói giá trị trường `version`.
- Dấu ba chấm dùng một ký tự "…", không dùng "...".
- Gạch ngang chú thích dùng "—", không dùng "-" giữa câu.
- Thời lượng viết `40h`, `2 ngày`; phần trăm viết `80%`.

## 5. Cấu trúc file

- Mỗi file đúng một H1, là tên đối tượng của file.
- File hướng dẫn, giới thiệu và BRD đánh số H2: `## 1. Tên mục`, mục con `### 3.1. Tên mục`.
- File chỉ mục (`README.md`, `_sidebar.md`) không đánh số H2.
- Khối đầu file là blockquote tối đa 3 dòng. Dòng 1: `> Cập nhật: YYYY-MM-DD · <đối tượng và phiên bản>`. Dòng sau nêu người đọc hoặc nguồn.
- Dùng bảng khi có từ 3 cặp khoá–giá trị hoặc cần so sánh; còn lại dùng bullet.
- Checklist `- [ ]` chỉ dùng cho việc phải làm xong trước một mốc.
- Liên kết nội bộ: đường dẫn tương đối, không kèm số dòng. Liên kết ngoài: `<url>` hoặc `[chữ hiển thị](url)`.
- Trỏ tới mục khác thì ghi số mục: "mục 3.4", không dùng "phần trên", "bên dưới".

## 6. Thuật ngữ thống nhất

Mỗi khái niệm chỉ dùng một từ trong toàn bộ `docs/`.

| Thuật ngữ chuẩn | Nghĩa | Không dùng |
|---|---|---|
| skill | Đơn vị hướng dẫn cho agent | Skill (giữa câu), kỹ năng, plugin con |
| slash command | Lệnh dạng `/nqdev:<tên>` | command (khi đã gọi là slash command), lệnh tắt |
| plugin | Gói cài qua marketplace | extension, add-on, gói mở rộng |
| marketplace | Danh sách plugin để cài | store, chợ plugin, kho plugin |
| repo | Kho mã Git | repository (trong câu văn), project |
| repo đích | Repo của người dùng mà plugin đang làm việc trong đó | repo của bạn, target repo |
| bản phát hành | Phiên bản đã gắn tag và publish | bản release; "release" chỉ dùng cho tên workflow `release` |
| scope | Phạm vi cài `user`, `project`, `local` | phạm vi (khi nói 3 giá trị này) |
| workflow | Chuỗi bước dựng sẵn do `nqdev-task-flow` điều phối | luồng công việc, quy trình |
| mục | Phần được đánh số trong tài liệu | phần, chương |
| ước lượng | Tính thời gian và chi phí | estimate; "estimate" chỉ giữ trong tên skill `nqdev-requirement-estimator` |
| nghiệm thu | Đối chiếu code đã giao với BRD/PRD | acceptance test, UAT (khi nói bước review) |

## 7. Lỗi văn phong phát hiện và cách sửa

| # | Lỗi | Trước | Sau | Nơi |
|---|---|---|---|---|
| 1 | Dòng cập nhật đầu file không cùng khuôn | `> Soạn: 2026-11-20, cập nhật phiên bản: 2026-12-01 · …` | `> Cập nhật: 2026-12-01 · …` | `submit-plugin-directory.md` |
| 2 | Số viết lẫn chữ và chữ số | "hai bước", "bốn mục" cạnh "3 bước một lô", "5 câu hỏi" | "2 bước", "4 mục" | `huong-dan-cai-dat-va-su-dung.md` (mục 1), `huong-dan-nop-plugin.md` (mục 3.2, 3.4) |
| 3 | Tên sản phẩm hai dạng trong cùng file | "connector Google Drive (claude.ai)" | "Claude.ai" | `brd/nqdev.md` (mục 3, 9) |
| 4 | Heading dùng số nhiều tiếng Anh | "Skills (15)", "Slash commands (7)" | "Skill (15)", "Slash command (7)" | `huong-dan-cai-dat-va-su-dung.md` (mục 4.3, 4.4) |
| 5 | Ba chấm kiểu cũ | "file test..." | "file test…" | `submit-plugin-directory.md` (mục 3) |
| 6 | Câu dài nhiều mệnh đề | "Repo public chỉ có branch `dist` và `gh-pages`, không có `main`, nên để trống (nhánh mặc định) hay nhập `main` đều không đúng" | Tách 2 câu, nêu kết luận trước | `huong-dan-nop-plugin.md` (mục 3.4) |
| 7 | Trật tự từ khó đọc | "có chạy hay không chưa được tài liệu xác nhận" | "tài liệu chưa xác nhận …" | `huong-dan-cai-dat-va-su-dung.md` (mục 4.1) |
| 8 | Động từ mơ hồ cho nội dung kỹ thuật | "Các trường dưới đây đoán theo form" | "Các trường trong file này suy ra từ mô tả form (chưa xem trực tiếp)" | `submit-plugin-directory.md` (đầu file) |

## 8. Nhật ký sửa

| Ngày | File | Thay đổi chính |
|---|---|---|
| 2026-12-01 | `_style-guide.md` | Bản đầu: quy ước văn phong, bảng thuật ngữ, danh sách lỗi phát hiện |
| 2026-12-01 | `huong-dan-cai-dat-va-su-dung.md` | Số đếm sang chữ số (mục 1, 3.5, 4.1, 4.5, 9, 9.3); heading "Skill (15)", "Slash command (7)"; sửa trật tự từ mục 4.1; bỏ "ở trên"/"như trên"; `plans/....md` → `plans/<tên plan>.md` |
| 2026-12-01 | `gioi-thieu-cac-skill.md` | Số đếm sang chữ số (mục 4, 4 phần Code và test, 4 phần Review) |
| 2026-12-01 | `huong-dan-nop-plugin.md` | Số đếm sang chữ số (mục 1, 3.2, 3.4, 3.5); tách câu dài mục 3.4; "..." → "…"; "bảng bên dưới" → "bảng trong mục 3.2"; bỏ "hoàn toàn" |
| 2026-12-01 | `submit-plugin-directory.md` | Dòng đầu theo khuôn `> Cập nhật:`; bỏ "đoán"; "..." → "…"; "Mục 2 bên dưới" → "Dùng mục 2"; "command" → "slash command" (mục 3, 4); tiêu đề file và mục 6 dùng "nộp" thay "submit" |
| 2026-12-01 | `brd/README.md` | "ở trên" bỏ; cột Module dùng "slash command" |
| 2026-12-01 | `brd/nqdev.md` | "Claude.ai" thống nhất (mục 3, 4, 9); số đếm sang chữ số (mục 4, 5, 7, 8); "command" → "slash command"; nối lại dòng BR-NQDEV-028 bị dính bảng; `plans/....md` → `plans/<tên plan>.md`; "Phần dưới đây" → "Mục này" |
| 2026-12-01 | `brd/_TEMPLATE.md` | Chú thích lồng `<!-- … -->` ở dòng 9 viết lại để không cắt khối HTML comment |
| 2026-12-01 | `_sidebar.md` | "Thông tin submit plugin" → "Thông tin nộp plugin" |
