---
name: quyit-token-insight
description: "Dùng khi người dùng gõ /quyit-token-insight hoặc nói \"báo cáo token\", \"chi phí token của project này\", \"mở session mới tốn bao nhiêu token\". Đọc log Claude Code của project đang mở (toàn bộ thời gian còn lại), xuất báo cáo Markdown vào draft/: hiệu quả token, token khi mở session mới và khi đổi tài khoản giữa session, chi phí USD ước tính theo giá models.dev. Chạy tường minh vì ghi file. Không dùng để xem hoá đơn, gộp nhiều project hay lọc theo ngày."
license: Apache-2.0
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: 1.1.1
author: Nguyễn Quý
created_date: 2026-12-29
updated_date: 2026-12-29
allowed-tools: Read Edit Glob Bash(python:*) Bash(python3:*) Bash(git check-ignore:*)
disable-model-invocation: true
metadata:
  author: Nguyễn Quý
  version: "1.1.1"
  created_date: "2026-12-29"
  updated_date: "2026-12-29"
---

# quyit-token-insight

Script tính mọi con số; AI chỉ đọc kết quả và viết nhận xét. Skill không có tham số.

## Yêu cầu
- Python 3.8 trở lên, chỉ dùng thư viện chuẩn.
- Cần mạng tới `https://models.dev` cho phần chi phí (Báo cáo 3). Không có mạng thì báo cáo token vẫn đầy đủ, phần chi phí ghi "không lấy được giá".
- Log Claude Code của project nằm trên máy này: `<CLAUDE_CONFIG_DIR hoặc ~/.claude>/projects/<thư mục gốc đã mã hoá>/`. Chạy bằng công cụ khác (OpenCode, Gemini CLI, Codex CLI) vẫn chỉ đọc được log của Claude Code; Claude.ai không có log này.

## Quy trình
1. Đứng ở thư mục gốc của project đang mở (không `cd` vào thư mục skill, vì script suy thư mục log từ thư mục đang đứng).
2. Chọn file đích `draft/token-report-YYYY-MM-DD.md`. File đã có thì thêm hậu tố (`-b`, `-c`...), không xoá file cũ. Script tự tạo `draft/` và từ chối ghi đè.
3. Chạy (dùng đường dẫn tới script trong thư mục skill; máy chỉ có `python3` thì dùng `python3`):
   `python -I "<thư mục skill>/scripts/token_report.py" "draft/token-report-YYYY-MM-DD.md"`
   Script báo lỗi thì chuyển lại nguyên lỗi cho người dùng và dừng: không trỏ `--log-dir` sang project khác để đoán, không tự đọc JSONL thay script.
4. Đọc báo cáo script in ra. Không đọc file log, không tự cộng hay tính lại token và tiền, không tự tra giá để bù phần "không có giá".
5. Thêm vào cuối file báo cáo mục `## Nhận xét và đề xuất`: 3 đến 5 ý ngắn, mỗi ý dẫn một con số có trong báo cáo. Không có số liệu thì không viết ý đó.
6. Nhắc người dùng kiểm tra `.gitignore` đã bỏ qua `draft/` chưa (`git check-ignore draft/<file>` khi là git repo). Không tự sửa `.gitignore`, không commit.
7. Tóm tắt trong chat: đường dẫn file, tổng token, cache hit, tổng chi phí ước tính (kèm phần chưa gồm vì không có giá, hoặc "không lấy được giá"), trung vị khi mở session mới, số lần đổi tài khoản, số dòng bị bỏ qua.

## Quy tắc nhận xét
- Không khẳng định "đổi tài khoản làm mất cache". Đó là giả thuyết: không có lần đổi nào thì nói "không có dữ liệu"; có thì chỉ nêu số đo kèm số đối chứng (hoặc nói không có đối chứng), và bỏ qua dòng "có nguyên nhân khác" khi rút nhận xét.
- Chi phí là ước tính theo giá API công khai: không gọi là hoá đơn hay số tiền đã trả.

## Giới hạn (nêu cho người dùng khi liên quan)
- "Toàn bộ thời gian" chỉ là phần log còn lại; Claude Code có thể đã xoá log cũ.
- Định dạng JSONL là nội bộ của Claude Code, có thể đổi theo phiên bản.
- Token mở session mới gồm cả tin nhắn đầu tiên của người dùng.
- Phần đổi tài khoản dựa trên bản ghi `session-owner` và dòng chép trong file fork; file log gốc đã bị xoá thì không tính được lần đổi đó. Bảng đối chứng chỉ gồm các lần mở lại tạo file fork, thường có rất ít mẫu.
- Log không ghi đủ mọi token Claude Code đã dùng: so với bản ghi `cost-state` do Claude Code tự tính, chi phí theo log của vài session đã kiểm thấp hơn khoảng 15 đến 20%. Coi số token là mức tối thiểu.
- Chi phí áp giá hiện tại trên models.dev cho mọi request cũ; chưa tính hệ số của fast mode, Batch, `inference_geo`, hay phí tool phía server.
- Model Claude dùng giá provider `anthropic`, model khác dùng giá của hãng làm ra nó; không khớp chính xác ID hoặc thiếu giá cho loại token đã dùng thì request "không có giá", không nằm trong tổng.
- Giá của hãng khác mới kiểm bằng dữ liệu giả lập. Cache ghi không rõ loại tính theo giá 5 phút, có thể thấp hơn thực tế.
- Project có đường dẫn rất dài, thư mục log bị Claude Code rút gọn tên, thì script báo không thấy log.

## Riêng tư
Log chỉ đọc. Script chỉ tải file giá công khai về, không gửi token, tên model hay dữ liệu log đi đâu. Báo cáo không chứa nội dung hội thoại, email, `accountUuid` hay đường dẫn tuyệt đối; tài khoản hiện là A, B..., session hiện 8 ký tự đầu của ID. Phần nhận xét cũng phải giữ quy tắc này.

## Kiểm thử
`python -I "<thư mục skill>/scripts/test_token_report.py"`
