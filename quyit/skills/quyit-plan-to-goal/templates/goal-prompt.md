# Mẫu lệnh /goal

Chỉ lấy khối lệnh bên dưới (từ `/goal` đến hết), không lấy dòng tiêu đề này.

/goal Đọc và thực hiện plan tại đường dẫn `plans/<name-of-file-plan>.md` cho đến khi hoàn thành.

Trong quá trình thực hiện:
- Chủ động thực hiện song song các công việc nếu có thể, miễn là chúng độc lập và không xung đột với nhau.
- Nếu các bước có phụ thuộc hoặc có nguy cơ xung đột file/tài nguyên, hãy thực hiện tuần tự để đảm bảo an toàn.
- Nếu có vấn đề không rõ ràng hoặc xung đột thông tin, hãy hỏi lại tôi để làm rõ trước khi tiếp tục.
- Không tự suy diễn, không bịa đặt thông tin.
- Không tự commit, push hay tạo branch/tag; dừng lại và hỏi tôi khi cần.

Sau khi hoàn thành toàn bộ các bước của plan:
- Thêm một đầu việc mới vào bảng tiến độ (progress table) trong plan: "Review lại các bước đã làm của plan".
- Chèn đầu việc này ngay trước dòng "Bàn giao" (dòng bàn giao luôn đứng cuối bảng) và đánh số lại dòng bàn giao.
- Giao đầu việc này cho `opencode` thực hiện.
- Ghi rõ trong bảng tiến độ: người thực hiện là `opencode`, trạng thái là `pending` (hoặc trạng thái phù hợp theo format hiện có của bảng).
- Không tự thực hiện việc review này; chỉ ghi nhận và giao việc.
