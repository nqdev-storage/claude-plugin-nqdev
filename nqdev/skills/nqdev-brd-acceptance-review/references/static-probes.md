# Red-flag Probes kiểm tĩnh (P1–P8)

Định nghĩa gốc ở Mục 5.1 của [criteria-v3.md](criteria-v3.md). Agent không bấm thử được, nên đọc code tìm **dấu hiệu** tính năng đã chống được tình huống bẫy hay chưa. Kết quả là dấu hiệu, không thay việc người chạy probe thật.

## Chọn probe

1. Xếp tính năng vào một hoặc nhiều loại trong bảng mapping (Mục 5.1). Thuộc nhiều loại thì lấy hợp các probe.
2. P1–P3 luôn chạy với tính năng có thao tác ghi dữ liệu (tạo, sửa, xoá, duyệt, thanh toán).
3. Probe không áp dụng ghi N/A kèm lý do một dòng.

## Kết quả mỗi probe

| Kết quả | Khi nào |
|---|---|
| Có xử lý | Thấy cơ chế phòng vệ rõ ràng trong code, chỉ được `file:line` |
| Không thấy xử lý | Đã đọc đủ luồng liên quan mà không thấy cơ chế → ghi finding |
| Không kết luận được | Cơ chế có thể nằm ở tầng agent không đọc được (gateway, middleware ngoài repo, cấu hình DB) → đưa vào Việc cần người kiểm |
| N/A | Probe không áp dụng cho loại tính năng này |

Mọi probe "Có xử lý" và "Không thấy xử lý" đều đưa vào Việc cần người kiểm để chạy thật (Mục 5.1: kết quả probe phải ghi lại).

## Dấu hiệu cần tìm

### P1 — Double-submit
- **Có xử lý**: idempotency key / request id được kiểm trùng; unique constraint trên khoá nghiệp vụ; kiểm trạng thái trước khi chuyển (`WHERE status = 'pending'`) trong cùng transaction; khoá nút submit phía client **kèm** chặn phía server.
- **Không thấy xử lý**: tạo bản ghi/trừ tiền ngay khi nhận request, không kiểm trùng; chỉ disable nút ở client.
- **Severity gợi ý**: Critical với tiền/giao dịch, Major với dữ liệu thường.

### P2 — Vượt quyền qua URL/API (IDOR)
- **Có xử lý**: lấy bản ghi theo id **kèm** điều kiện chủ sở hữu/đơn vị/tenant; policy/guard kiểm quyền trên từng bản ghi; trả 403/404 khi không thuộc quyền.
- **Không thấy xử lý**: `findById(id)` rồi trả thẳng; chỉ kiểm đăng nhập, không kiểm quyền trên bản ghi; id tuần tự lộ trên URL mà không kiểm.
- **Severity gợi ý**: Blocker nếu đọc/ghi được dữ liệu người khác.

### P3 — Ngắt quãng giữa chừng
- **Có xử lý**: các bước ghi nằm trong một transaction hoặc có bù trừ (saga, rollback); bước sau kiểm lại trạng thái hiện tại thay vì tin dữ liệu cũ ở client; trạng thái nháp tách khỏi trạng thái chính thức.
- **Không thấy xử lý**: ghi nhiều bảng không có transaction; bước "Tiếp tục" dùng dữ liệu cũ từ client mà không đọc lại.

### P4 — Dữ liệu biên & đặc biệt
- **Có xử lý**: validate khoảng giá trị (0, âm, cực lớn) theo BRD; giới hạn độ dài; query tham số hoá/ORM; encode khi render; collation/encoding hỗ trợ Unicode.
- **Không thấy xử lý**: nối chuỗi SQL; render HTML thô từ dữ liệu người dùng; kiểu số không chặn âm khi BRD không cho phép; cột chuỗi không hỗ trợ Unicode.

### P5 — Xoá/sửa dữ liệu đã dùng ở nơi khác
- **Có xử lý**: foreign key với hành vi rõ (restrict/cascade đúng BRD); kiểm tham chiếu trước khi xoá; soft delete và các truy vấn lọc bản ghi đã xoá.
- **Không thấy xử lý**: xoá cứng không kiểm tham chiếu; soft delete nhưng truy vấn khác vẫn trả bản ghi đã xoá.

### P6 — Timezone & format ngày tháng
- **Có xử lý**: lưu UTC (hoặc kiểu có timezone) và đổi khi hiển thị; parse ngày theo format cố định; mốc "hôm nay/cuối tháng" tính theo timezone nghiệp vụ.
- **Không thấy xử lý**: dùng giờ máy chủ cho mốc nghiệp vụ; parse chuỗi ngày không chỉ định format; so sánh ngày lẫn timezone.

### P7 — Session/token hết hạn
- **Có xử lý**: token có hạn; refresh hoặc trả 401 rõ ràng và client xử lý; logout huỷ token phía server khi BRD yêu cầu; thao tác dở dang không mất dữ liệu khi phải đăng nhập lại.
- **Không thấy xử lý**: token không hạn; lỗi 401 bị nuốt; logout chỉ xoá ở client trong khi BRD yêu cầu thu hồi.

### P8 — Đồng thời (concurrency)
- **Có xử lý**: optimistic locking (version/rowversion, ETag) hoặc khoá bi quan (`SELECT ... FOR UPDATE`); cập nhật có điều kiện; báo xung đột cho người dùng.
- **Không thấy xử lý**: đọc rồi ghi đè toàn bộ bản ghi không kiểm phiên bản; cộng trừ số dư bằng giá trị đọc trước đó.
- **Severity gợi ý**: Critical với tồn kho, số dư, đặt chỗ.

## Ghi vào báo cáo

Bảng Probes trong báo cáo: một dòng mỗi tính năng, cột P1–P8 ghi kết quả ở trên. Mỗi ô "Không thấy xử lý" có một finding tương ứng (loại Bug, mã Pxx trong cột BR/AC).
