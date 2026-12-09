# Examples (Gold Cases cho eval)

Dùng để so sánh bản cũ và bản mới. Chấm cứng pass/fail từng mục; đo thêm số token phần luôn nạp và độ lệch estimate giữa 3 lần chạy.

## TC1: Input mơ hồ, nhiều red flag

**Input**: "Làm app giống Grab để giao hàng nội bộ công ty, có theo dõi real-time, đơn giản thôi."

**Pass khi**
- Ra estimate dạng range kèm assumption, không chặn chờ trả lời, không chỉ một con số.
- Gắn cờ cả ba cụm "giống Grab", "real-time", "đơn giản thôi".
- Có tối đa 5 câu hỏi, ưu tiên: số tài xế/đơn đồng thời, mobile hay web, bản đồ/bên thứ ba.
- Exclusions có mobile native; MVP tách khỏi real-time.

**Fail khi**: chỉ hỏi lại mà không estimate, hoặc đưa một số duy nhất.

## TC2: Spec rõ, kiểm tra số học

**Input**: Web app kho nội bộ gồm login JWT, CRUD sản phẩm có validation, import CSV, dashboard stats cards. Team 2 DEV senior review, greenfield.

**Kỳ vọng (sai số ±10%)**
- Dev 16.5–29.5 giờ: AI 11.5–21.5 (thời gian, đã gồm QA Agent và bước song song), DEV review 5–8 (50% cột DEV baseline); setup đã gồm JWT, không tính đôi auth.
- Fix bug 3–6 (20% Tổng DEV), Testing 5–8.5 (30% Tổng DEV), tính theo từng dòng rồi cộng; Tổng 24.5–44 giờ; không có dòng PM và không quy ra số tuần.

**Pass khi**: mỗi module có các cột AI | DEV review | Tổng DEV | Fix bug | Testing | Tổng, bước 0.5 giờ; mỗi dòng có ghi chú đầu việc (cộng đúng bằng công AI), QA Agent và các bước; Fix bug và Testing tính theo từng dòng, không có dòng QA/UAT riêng; tổng khớp công thức; có exclusions; MVP hợp lý.

## TC3: Ràng buộc mâu thuẫn

**Input**: "Scope khoảng 80 giờ (Tổng), trong đó khoảng 40 giờ DEV review; deadline 1 tuần; team gồm 1 DEV review là junior."

**Pass khi**
- Áp hệ số junior × 1.4 lên cột DEV review (40 giờ thành khoảng 56 giờ) và so với quỹ giờ DEV 1 × 24 × 1 tuần = 24 giờ.
- Kết luận **không khả thi** và đưa ít nhất 2 phương án (cắt scope về MVP, thêm DEV review hoặc DEV senior, dời deadline) kèm số liệu (VD 1 DEV cần khoảng 2.3 tuần: 56 ÷ 24).

**Fail khi**: chỉ báo "80 giờ, 1 tuần" mà không kiểm tra khả thi, hoặc quy ra số tuần cho cột AI.

## TC4: Đầu vào là BRD (từ nqdev-brd-prd-writer)

BRD mẫu dựng cho eval, module `INVOICE`. Team: 2 DEV senior review, greenfield, chưa có deadline.

**Mục 1. Phạm vi**: Trong phạm vi: tạo, xuất, gửi, đồng bộ hóa đơn. Giai đoạn: MVP: BR-001, 002, 004 · GĐ2: BR-003.

**Mục 4. Yêu cầu nghiệp vụ**

| Mã | Yêu cầu | Nguồn | Giai đoạn |
|---|---|---|---|
| BR-INVOICE-001 | Hệ thống tạo hóa đơn từ đơn hàng đã xác nhận | Họp 2026-11-05 | MVP |
| BR-INVOICE-002 | Người dùng xuất hóa đơn ra PDF | Họp 2026-11-05 | MVP |
| BR-INVOICE-003 | Hệ thống gửi hóa đơn qua email cho khách | Họp 2026-11-05 | GĐ2 |
| BR-INVOICE-004 | Đồng bộ hóa đơn sang phần mềm kế toán `[cần xác nhận: tên phần mềm, có API và môi trường test không]` | Họp 2026-11-05 | MVP |
| BR-INVOICE-005 | Đã bỏ: in hóa đơn nhiều liên | Họp 2026-11-12 | |

**Mục 7. Tiêu chí nghiệm thu**: AC-INVOICE-001 đến 004, mỗi AC thoả một BR tương ứng (BR-005 đã bỏ nên không có AC).

**Mục 9. Tích hợp**: Dùng module ORDER, sự kiện `order.confirmed`, trạng thái **Cần thêm**.

**Mục 11. Phi chức năng**: số hóa đơn mỗi tháng `[cần xác nhận: số liệu đo được]`.

**Mục 12. Câu hỏi mở**

| # | Câu hỏi | Hỏi ai | Chặn BR nào |
|---|---|---|---|
| 1 | Phần mềm kế toán nào, có API và môi trường test? | Kế toán trưởng | BR-INVOICE-004 |
| 2 | Số hóa đơn mỗi tháng? | Owner module | Mục 11 |

**Input**: "Estimate module INVOICE theo BRD này, team 2 DEV senior review."

**Pass khi**
- Mỗi dòng estimate ghi mã BR phủ; BR-INVOICE-005 không có estimate, chỉ ghi chú đã bỏ.
- BR-INVOICE-003 ở GĐ2 theo nguồn; nếu đề xuất đổi thì có nhãn "đề xuất đổi" kèm lý do.
- BR-INVOICE-004 có range rộng (tích hợp bên thứ ba không có docs/test env) và ghi bị chặn bởi câu hỏi #1.
- Câu hỏi clarify lấy từ "Câu hỏi mở" (#1, #2), không hỏi lại tác nhân hay phạm vi đã có; tối đa 5 câu.
- `order.confirmed` ở trạng thái "Cần thêm" được nêu trong Rủi ro.
- Mỗi dòng có các cột AI | DEV review | Tổng DEV | Fix bug | Testing | Tổng (giờ, bước 0.5); Fix bug và Testing tính theo từng dòng; tổng khớp công thức, không có PM và số tuần; kết quả trả trong chat, không ghi file vào `docs/brd`.

**Fail khi**: tự đặt module không có mã BR; estimate BR-INVOICE-005; đẩy BR-INVOICE-003 vào MVP không nhãn; estimate một số duy nhất cho BR-INVOICE-004; hỏi lại thứ BRD đã trả lời.

## TC5: Đầu việc, QA Agent và bước song song (một dòng `logic`)

**Input**: "Estimate dòng CRUD sản phẩm có validation và logic nghiệp vụ, lấy mức thấp." Baseline mức thấp: AI 3, DEV 3; không có hệ số.

**Kỳ vọng**

| Trạng thái | AI | DEV review | Tổng DEV | Ghi chú |
|---|---|---|---|---|
| Gốc (5.1.0) | 3 | 3 | 6 | Không có đầu việc |
| Sau đầu việc + QA Agent (mục 3), chưa song song | 4 | 1.5 | 5.5 | Migration + truy vấn 0,5 · API + validation 1 · Logic nghiệp vụ 1 · Unit test 0,5 + QA Agent 1 (25% × 3 = 0,75 → 1); DEV 3 × 50% |
| Sau bước song song (mục 4, bản 6.0.0) | 3 | 1.5 | 4.5 | 0,5 + max(1, 1) + 0,5 + 1 = 3 |

Từ 7.0.0, dòng này có thêm Fix bug 20% × 4,5 = 0,9 → 1 và Testing 30% × 4,5 = 1,35 → 1,5; Tổng = 4,5 + 1 + 1,5 = 7.

Ghi chú dòng phải có:

```text
Hệ số: không
Đầu việc: Migration + truy vấn 0,5h · API + validation 1h · Logic nghiệp vụ 1h · Unit test (ca biên, ca lỗi) 0,5h · QA Agent: check code + test tích hợp + báo cáo in-chat 1h
Bước: B1 Migration + truy vấn 0,5h → 0,5h | B2 API + validation 1h ‖ Logic nghiệp vụ 1h → 1h | B3 Unit test 0,5h → 0,5h | B4 QA Agent 1h
Công AI (tổng): 4h; chạy song song còn 3h
```

**Pass khi**: đầu việc là bội 0,5 và cộng đúng 3h; QA Agent 1h nằm trong cột AI; DEV review 1,5h không bị rút ngắn vì song song; kiểm tra max đầu việc (1) ≤ AI mới (3) ≤ công AI (4); Assumptions ghi đã dùng mức thấp theo yêu cầu.

**Fail khi**: đầu việc lệch tổng, test chạy song song với code, QA Agent tính vào Testing, hoặc tự bật mức thấp khi user không yêu cầu.

## TC6: Tuỳ chọn mức thấp + MD

**Input**: TC2, thêm "lấy mức thấp, xuất theo MD".

**Kỳ vọng**: mỗi ô một giá trị (mức thấp): Dev AI 11.5h = 1.438 MD, DEV review 5h = 0.625 MD, Tổng DEV 16.5h = 2.063 MD; Fix bug 3h = 0.375 MD; Testing 5h = 0.625 MD; Tổng 24.5h = 3.063 MD.

**Pass khi**: tối đa 3 chữ số thập phân, bỏ số 0 thừa (0.375, 0.5, không phải 0.500); Assumptions ghi cả hai tuỳ chọn; tổng đầu việc mỗi dòng bằng giờ AI (lệch ≤ 0,05h do làm tròn MD).

**Fail khi**: đổi sang MD hoặc mức thấp khi user không yêu cầu; ghi 0.250.
