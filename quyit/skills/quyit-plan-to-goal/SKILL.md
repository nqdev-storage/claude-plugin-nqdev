---
name: quyit-plan-to-goal
description: "Dùng khi người dùng gõ /quyit-plan-to-goal [file plan] hoặc nói \"giao plan cho goal\", \"chạy plan bằng /goal\", \"tạo lệnh goal cho plan\", \"đưa plan vào goal\". Kiểm tra plan trong plans/ (do nqdev-write-plan tạo) rồi in lệnh /goal theo mẫu cố định để người dùng tự dán; skill không tự chạy /goal và không ghi file. Tham số: đường dẫn plan (tùy chọn); bỏ trống thì liệt kê plan approved/in_progress để chọn. Không dùng để viết hoặc cập nhật plan (nqdev-write-plan), điều phối từng bước có duyệt (nqdev-task-flow), hay tự thực thi plan."
license: Apache-2.0
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: 1.0.0
author: Nguyễn Quý
created_date: 2026-12-24
updated_date: 2026-12-24
allowed-tools: Read Glob Grep
argument-hint: "[plans/<file>.md]"
metadata:
  author: Nguyễn Quý
  version: "1.0.0"
  created_date: "2026-12-24"
  updated_date: "2026-12-24"
---

# quyit-plan-to-goal

Kiểm tra một plan trong `plans/` rồi in lệnh `/goal` theo mẫu `templates/goal-prompt.md` để người dùng dán và chạy.

## Tham số
- Đường dẫn plan (tùy chọn): `plans/<file>.md`. Bỏ trống thì làm bước 1.

## Quy trình
1. Không có tham số: tìm `plans/*.md` có frontmatter `status` là `approved` hoặc `in_progress`, liệt kê (tên file + dòng tiêu đề), hỏi người dùng chọn một. Không có plan nào thì báo và dừng.
2. Kiểm tra plan đã chọn, không đạt thì dừng và nói rõ lý do, không in lệnh:
   - File tồn tại và nằm trong `plans/`.
   - Có bảng "Tiến độ". Bảng thiếu cột `Assign` thì báo cho người dùng, không tự sửa plan.
   - `status`: `approved` hoặc `in_progress` thì đạt. `planning`: hỏi người dùng đã duyệt plan chưa, chưa xác nhận thì không in lệnh. `completed`, `blocked`, `paused`: dừng và báo lý do.
   - Frontmatter thiếu `status`: hỏi người dùng. `status` khác các giá trị trên (VD `done`): dừng, báo giá trị đọc được, không đoán.
3. Đọc `templates/goal-prompt.md`. Chỉ lấy khối lệnh từ `/goal` đến hết (bỏ dòng tiêu đề và dòng chú thích phía trên). Thay `<name-of-file-plan>` bằng tên file plan không có đuôi `.md`; giữ nguyên tiền tố `plans/` có sẵn trong mẫu. In kết quả trong một khối code để người dùng dán.
4. Ghi chú sau khối lệnh: cần `/goal` có sẵn trong công cụ đang dùng; skill không tự gọi `/goal`.

## Nguyên tắc
- Chỉ đọc: không sửa plan, không ghi file, không cài công cụ bên thứ ba.
- Không đổi câu chữ của mẫu ngoài đường dẫn plan.
- Không bịa: thiếu thông tin thì hỏi.
