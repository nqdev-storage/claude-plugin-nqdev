---
name: quyit-plan-to-goal
description: 'Dùng khi người dùng gõ /quyit-plan-to-goal [file plan] [--run] hoặc nói "giao plan cho goal", "chạy plan bằng /goal", "tạo lệnh goal cho plan", "đưa plan vào goal". Kiểm tra plan trong plans/ (do nqdev-write-plan tạo) rồi dựng lệnh /goal theo mẫu cố định. Mặc định chỉ in lệnh để người dùng tự dán, không ghi file. Tham số: đường dẫn plan (tùy chọn, bỏ trống thì liệt kê plan approved/in_progress để chọn); --run: sau khi kiểm tra plan thì làm theo nội dung mẫu ngay trong phiên hiện tại (sửa file theo plan, cập nhật bảng Tiến độ), không in lệnh. Không dùng để viết hoặc cập nhật plan (nqdev-write-plan) hay điều phối từng bước có duyệt (nqdev-task-flow).'
license: Apache-2.0
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: 1.2.1
author: Nguyễn Quý
created_date: 2026-12-24
updated_date: 2026-12-31
allowed-tools: Read Glob Grep
argument-hint: "[--run] [plans/FILE.md]"
disable-model-invocation: true
metadata:
  author: Nguyễn Quý
  version: "1.2.1"
  created_date: "2026-12-24"
  updated_date: "2026-12-31"
---

# quyit-plan-to-goal

Kiểm tra một plan trong `plans/` rồi dựng lệnh `/goal` theo mẫu `templates/goal-prompt.md`: mặc định in ra để người dùng dán; có `--run` thì thực hiện plan ngay trong phiên hiện tại.

## Tham số

- Đường dẫn plan (tùy chọn): `plans/<file>.md`. Bỏ trống thì làm bước 1.
- `--run` (tùy chọn): chạy luôn thay vì in lệnh (bước 4b).

## Quy trình

1. Không có đường dẫn plan: tìm `plans/*.md` có frontmatter `status` là `approved` hoặc `in_progress`, liệt kê (tên file + dòng tiêu đề), hỏi người dùng chọn một. Không có plan nào thì báo và dừng.
2. Kiểm tra plan đã chọn (giống nhau cho cả hai chế độ), không đạt thì dừng và nói rõ lý do, không in lệnh, không chạy:
   - File tồn tại và nằm trong `plans/`.
   - Có bảng "Tiến độ". Bảng thiếu cột `Assign` thì báo cho người dùng, không tự sửa plan.
   - `status`: `approved` hoặc `in_progress` thì đạt. `planning`: hỏi người dùng đã duyệt plan chưa, chưa xác nhận thì không in lệnh. `completed`, `blocked`, `paused`: dừng và báo lý do.
   - Frontmatter thiếu `status`: hỏi người dùng. `status` khác các giá trị trên (VD `done`): dừng, báo giá trị đọc được, không đoán.
3. Đọc `templates/goal-prompt.md`. Chỉ lấy khối lệnh từ `/goal` đến hết (bỏ dòng tiêu đề và dòng chú thích phía trên). Thay `<name-of-file-plan>` bằng tên file plan không có đuôi `.md`; giữ nguyên tiền tố `plans/` có sẵn trong mẫu.
   4a. Không có `--run`: in khối lệnh đã thay trong một khối code để người dùng dán. Ghi chú sau khối lệnh: cần `/goal` có sẵn trong công cụ đang dùng; skill không tự gọi `/goal`. Sau đó in nguyên văn bảng lệnh và dòng cuối của mục "Theo dõi goal" bên dưới, đặt ngoài khối code để không lẫn vào điều kiện goal.
   4b. Có `--run`: không in lệnh. Bỏ tiền tố `/goal ` ở đầu khối lệnh, coi phần còn lại là chỉ dẫn và thực hiện plan ngay trong phiên hiện tại, tuân thủ đủ từng gạch đầu dòng của mẫu:
   - Việc độc lập thì làm song song, có phụ thuộc thì làm tuần tự.
   - Mơ hồ thì hỏi, không bịa.
   - Không tự commit, push, tạo branch hay tag.
   - Cuối cùng chèn dòng review giao opencode trước dòng Bàn giao; không tự review.
   - Cập nhật bảng Tiến độ của plan khi xong từng bước. Plan `in_progress` thì tiếp từ bước còn lại trong bảng.
   - Giới hạn cần nói với người dùng: skill không gọi được `/goal` thật nên không có Stop hook giữ phiên chạy đến khi xong. Phiên dừng giữa chừng thì gọi lại `/quyit-plan-to-goal <plan> --run` (tiếp từ bảng Tiến độ) hoặc dán lệnh `/goal`.

## Theo dõi goal

Chỉ in ở chế độ mặc định; `--run` không tạo goal nên không in.

| Lệnh | Tác dụng |
|---|---|
| `/goal <điều kiện>` | Đặt goal, Claude tự làm tiếp qua nhiều lượt đến khi đạt. Mỗi phiên một goal, đặt goal mới sẽ thay goal cũ |
| `/goal` | Xem goal hiện tại: điều kiện, thời gian chạy, số lượt, số token và lý do ở lần kiểm tra gần nhất |
| `/goal clear` | Hủy goal |

Khi goal đang chạy, terminal hiện `◎ /goal active` kèm thời gian; số lượt và token xem bằng `/goal`.

## Nguyên tắc

- Luôn trả lời bằng tiếng Việt (lời dẫn, câu hỏi, lý do dừng, ghi chú), kể cả khi plan hoặc phiên dùng ngôn ngữ khác; giữ nguyên thuật ngữ kỹ thuật, lệnh và đường dẫn.
- Chế độ mặc định chỉ đọc: không sửa plan, không ghi file, không cài công cụ bên thứ ba.
- `--run` được sửa file theo plan và cập nhật bảng Tiến độ; mọi thao tác ghi vẫn phải xin quyền như thường.
- Không đổi câu chữ của mẫu ngoài đường dẫn plan.
- Không bịa: thiếu thông tin thì hỏi.
