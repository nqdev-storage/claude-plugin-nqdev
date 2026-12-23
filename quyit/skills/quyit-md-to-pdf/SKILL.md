---
name: quyit-md-to-pdf
description: "Dùng khi người dùng gõ /quyit-md-to-pdf hoặc nói \"xuất PDF từ markdown\", \"md to pdf\", \"convert .md sang pdf\", \"in tài liệu markdown ra PDF\". Chuyển một file Markdown thành PDF A4 gọn, không ngắt trang vô lý (đề mục và câu dẫn luôn cùng trang với nội dung ngay sau), bằng Python stdlib + Edge/Chrome/Chromium headless, không cần pandoc. Chạy tường minh vì ghi file PDF và chạy trình duyệt. Tham số: file .md (bắt buộc), file .pdf (tùy chọn, mặc định cùng thư mục và cùng tên). Không dùng để sửa nội dung Markdown, viết tài liệu, hay chuyển sang định dạng khác (docx, html)."
license: Apache-2.0
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: 1.0.1
author: Nguyễn Quý
created_date: 2026-12-03
updated_date: 2026-12-23
allowed-tools: Read, Glob, Bash
argument-hint: "<file.md> [file.pdf]"
disable-model-invocation: true
metadata:
  author: Nguyễn Quý
  version: "1.0.1"
  created_date: "2026-12-03"
  updated_date: "2026-12-23"
---

# quyit-md-to-pdf

Markdown → HTML (CSS nhúng, ngắt trang) → PDF A4 bằng trình duyệt Chromium headless.

## Tham số
- `.md` (bắt buộc): file nguồn. Không sửa file này.
- `.pdf` (tùy chọn): mặc định cùng thư mục, cùng tên với `.md`.
- Mọi đường dẫn lấy từ tham số; không giả định cấu trúc thư mục hay tên dự án.

## Quy trình
1. Kiểm tra `.md` tồn tại. Nếu PDF đích đã có và không do skill này tạo, hỏi người dùng trước khi ghi đè; PDF cũ do skill tạo thì ghi đè.
2. Tạo thư mục tạm của hệ điều hành cho HTML trung gian (và venv nếu cần). Không ghi gì vào repo của người dùng.
3. Chuyển sang HTML (đường dẫn script tính từ thư mục skill):
   `python -I scripts/md2html.py "<in.md>" "<tmp>/out.html"`
4. Dò trình duyệt, ưu tiên Edge > Chrome > Chromium:
   - Windows: `%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe`, `%ProgramFiles%\Google\Chrome\Application\chrome.exe`
   - macOS: `/Applications/{Microsoft Edge,Google Chrome,Chromium}.app/Contents/MacOS/<tên app>`
   - Linux (trong PATH): `microsoft-edge`, `google-chrome`, `chromium`, `chromium-browser`

   Không thấy trình duyệt nào: báo lỗi rõ và dừng, không tải hay cài gì.
5. In PDF:
   `<trình duyệt> --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="<out.pdf>" "file:///<tmp>/out.html"`
6. Kiểm tra: chỉ coi là lỗi khi PDF không được tạo. Nếu PyMuPDF có sẵn: `PYTHONIOENCODING=utf-8 python scripts/check_pages.py "<out.pdf>"` (in dòng đầu/cuối từng trang, báo đề mục/câu dẫn đứng cuối trang). Chưa có PyMuPDF: dừng và hỏi người dùng; chỉ khi được đồng ý mới cài trong venv tạm (`python -m venv <tmp>/venv`). Không đồng ý thì bỏ qua bước kiểm tra và nói rõ.
7. Nếu PDF nằm trong repo, nhắc kiểm tra `.gitignore` có `*.pdf`. Không commit, không push.

## Markdown hỗ trợ
h1–h4, đoạn, bảng, code fence, blockquote, ul/ol lồng theo thụt lề, `---`, **bold**, `inline code`; link hiển thị như chữ thường; comment HTML bị bỏ.
- `<!-- SCREENSHOT: mô tả | Gợi ý: ... -->` + dòng `![caption](path)` ngay sau → khung nét đứt "[Ảnh cần chụp] ...".
- `![alt](path)`: file tồn tại thì nhúng, không thì khung tương tự.
- Không hỗ trợ: HTML thô, in nghiêng, footnote, task list, ảnh nằm giữa dòng chữ.

## Bẫy đã gặp
- `pip` có thể bị chặn ở Python hệ thống: bắt buộc dùng venv tạm, không dùng `--break-system-packages`.
- Chạy script kiểm tra với `PYTHONIOENCODING=utf-8` (console Windows lỗi tiếng Việt); lưu ý `python -I` bỏ qua biến này, `check_pages.py` đã tự ép UTF-8 nên chạy `-I` vẫn an toàn, dùng python trong venv tạm.
- Trên Windows lệnh Edge có thể trả về trước khi PDF ghi xong: chờ (poll tối đa khoảng 30 giây) đến khi file PDF xuất hiện rồi mới kết luận lỗi.
- Stderr của headless có nhiều dòng cảnh báo vô hại; chỉ báo lỗi khi PDF không tồn tại.
- Python xử lý dữ liệu không tin cậy (Markdown lạ) luôn chạy `-I`.
- Thiếu `pdftoppm` hoặc trình duyệt tích hợp không mở được file cục bộ thì không chụp trang được: chỉ kiểm tra bằng văn bản đầu/cuối trang, nói rõ giới hạn này và nhắc người dùng tự mở PDF xem màu sắc, tràn dòng.
- CSS `break-*` của Chromium không giữ được mọi ca (khối lồng, bảng dài); khối dài hơn một trang vẫn bị ngắt, nhưng không giữa dòng.

## Báo cáo cuối
Số trang, đường dẫn PDF, lỗi ngắt trang còn sót, những gì chưa kiểm tra được.
