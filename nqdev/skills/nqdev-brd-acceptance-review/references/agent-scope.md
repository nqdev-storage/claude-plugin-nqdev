# Phạm vi agent: kiểm được gì, phần nào cần người

Agent chỉ đọc code và tài liệu, không chạy ứng dụng. Bảng dưới chia từng mục của [criteria-v3.md](criteria-v3.md) thành:

- **Agent kiểm**: kết luận được từ code + tài liệu, ghi kết quả theo thang 7.1.
- **Một phần**: agent kiểm phần đọc được, phần còn lại đưa vào mục *Việc cần người kiểm* của báo cáo.
- **Cần người**: agent không kết luận; chỉ liệt kê để người kiểm, kèm gợi ý cần kiểm gì.

## Tiêu chí R01–R17

| Mã | Phạm vi | Agent kiểm từ đâu | Phần để người kiểm |
|---|---|---|---|
| R01 Truy xuất BRD | Agent kiểm | Mỗi BR/AC có nơi hiện thực (file/hàm/endpoint/màn hình); code mới không thuộc BR nào | |
| R02 Phạm vi | Agent kiểm | BR trong scope chưa có code (thiếu); code làm thêm ngoài BRD (ghi CR) | |
| R03 Mục tiêu nghiệp vụ | Một phần | Luồng có phục vụ đúng mục tiêu ghi trong BRD không | Xác nhận qua demo với PO/BA |
| R04 Luồng nghiệp vụ | Agent kiểm | Luồng chính, thay thế, ngoại lệ trong code so với UC/AC | |
| R05 Business rules | Agent kiểm | Công thức, điều kiện, chuyển trạng thái, thứ tự xử lý, hằng số SLA | Đối chiếu số liệu thật nếu công thức phụ thuộc dữ liệu |
| R06 Phân quyền | Agent kiểm | Check role/permission ở controller/service, lọc dữ liệu theo chủ sở hữu/đơn vị | Test thật theo từng role |
| R07 Dữ liệu | Agent kiểm | Validate đầu vào, ràng buộc schema, kiểu dữ liệu, transaction | |
| R08 Dữ liệu lịch sử | Một phần | Có migration không; field mới có default/nullable; code xử lý bản ghi cũ thiếu field; có script rollback | Chạy migration trên backup thật, đo thời gian, đối soát báo cáo cũ, rollback data plan |
| R09 Báo cáo/thông báo | Một phần | Nội dung, điều kiện và thời điểm gửi trong code | Kiểm file xuất, nội dung thực nhận |
| R10 Tích hợp/API | Agent kiểm | Contract (route, DTO, mã lỗi), auth, xử lý lỗi/timeout, retry, idempotency | Test tích hợp với hệ thống thật |
| R11 UX/UI | Cần người | | Demo + checklist UI; agent chỉ ghi chú nếu thông báo lỗi/nhãn trái BRD |
| R12 Phi chức năng | Cần người | Chỉ ghi dấu hiệu rõ (N+1, tải hết bảng, thiếu phân trang) | Test perf, thiết bị, trình duyệt |
| R13 Bảo mật & privacy | Một phần | Checklist 4.2 kiểm tĩnh: authn, authz/IDOR, validate/escape, log dữ liệu nhạy cảm, audit log, rate limit | Pentest, test bypass thật |
| R14 Chất lượng kỹ thuật | Agent kiểm | Có unit/integration test cho AC; logging; cấu hình CI có chạy test | Xem kết quả pipeline thật |
| R15 Tài liệu | Agent kiểm | API docs, README, release note, BRD/traceability có cập nhật theo thay đổi | |
| R16 Vận hành | Một phần | Cấu hình môi trường mới đã khai báo, script deploy/rollback, runbook | Backup, monitoring, chạy thử rollback |
| R17 Nghiệm thu | Cần người | Tổng hợp kết quả AC làm đầu vào | UAT, known issues, sign-off |

## Ngoài R01–R17

| Mục v3.0 | Phạm vi | Ghi chú |
|---|---|---|
| Entry Criteria E1–E7 (3.1) | Cần người | Agent chỉ ghi nhận E1 nếu BRD có version/ngày, E6 vì báo cáo có bảng Traceability. Các mục khác liệt kê để người xác nhận |
| Code Freeze Window (3.2) | Cần người | Không liệt kê chi tiết, chỉ nhắc nếu báo cáo dùng cho buổi review chính thức |
| Checklist từng tính năng (5) | Agent kiểm | Dùng làm câu hỏi khi đánh giá từng tính năng |
| Red-flag Probes (5.1) | Một phần | Kiểm tĩnh theo [static-probes.md](static-probes.md); chạy thật là việc của người |
| Triage, park-it (6) | Một phần | Agent ghi NC kèm 2 cách hiểu + impact; chốt phương án là BA/PO |
| Thang đánh giá, severity, SLA (7) | Agent kiểm | Áp dụng như văn bản |
| Evidence DoD (9) | Agent kiểm | Bản rút gọn cho code trong SKILL.md |
| Re-review (10.1) | Agent kiểm | Chế độ `--rereview` |
| Regression (10.2), rollback demo (10.4) | Cần người | Liệt kê phạm vi regression gợi ý theo module bị ảnh hưởng |
| Sign-off, waiver, Form A/B (11) | Cần người | Agent chỉ gợi ý dùng Form A (Must không đạt) hoặc Form B (còn Major) trong kết luận |
| Metrics (13) | Một phần | Báo cáo ghi các số tính được trong đợt: độ phủ, defect density, tỷ lệ NC, tỷ lệ CR, tỷ lệ probe phát hiện dấu hiệu |
| Sau Go-live (14) | Cần người | Không đưa vào báo cáo, trừ khi có migration (nhắc 14.2) |

## Quy tắc ghi kết quả

- Tiêu chí **Agent kiểm** có đủ căn cứ → Đạt / Đạt có điều kiện / Không đạt.
- Thiếu căn cứ trong BRD → NC. Thiếu căn cứ trong code (chưa đọc được, phụ thuộc cấu hình) → "Không kết luận được" + đưa vào Việc cần người kiểm.
- Tiêu chí không áp dụng (vd R10 khi không có API) → N/A, ghi lý do.
- Tiêu chí **Cần người** → không ghi Đạt/Không đạt; ghi "Cần người kiểm".
