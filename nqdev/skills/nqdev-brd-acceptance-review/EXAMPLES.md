# Examples — nqdev-brd-acceptance-review

Ví dụ minh hoạ (dự án giả định, không phải dữ liệu thật). Module `orders` dùng lại BRD mẫu của `nqdev-brd-prd-writer`.

## Ví dụ 1 — Review lần đầu một module

**Đầu vào:**
> `/nqdev:nqdev-brd-acceptance-review orders --base=main`

BRD `docs/brd/orders.md` version 1.2 (2026-11-25), 3 BR và 4 AC:

| Mã | Nội dung |
|---|---|
| AC-ORDERS-001 | Cho nhân viên bán hàng đã đăng nhập, Khi nhập đơn sỉ hợp lệ và bấm Gửi, Thì đơn ở trạng thái Chờ duyệt (BR-ORDERS-001) |
| AC-ORDERS-002 | Cho quản lý chi nhánh, Khi duyệt hoặc từ chối đơn Chờ duyệt, Thì đơn chuyển Đã duyệt/Từ chối; từ chối bắt buộc có lý do (BR-ORDERS-002) |
| AC-ORDERS-003 | Cho đơn trên 50 triệu đã được quản lý duyệt, Khi giám đốc duyệt, Thì đơn mới chuyển Đã duyệt (BR-ORDERS-003) |
| AC-ORDERS-004 | Cho kế toán, Khi xem đơn, Thì chỉ thấy đơn Đã duyệt (BR-ORDERS-002) |

**Kết quả:** file `docs/brd-review/2026-12-01-orders.md`:

```markdown
# Báo cáo nghiệm thu: orders

> **Ngày review:** 2026-12-01 · **Người review:** agent (chạy bởi QA)
> **BRD:** [docs/brd/orders.md](../brd/orders.md) · version 1.2
> **PRD:** không có
> **Phạm vi code:** diff `main...HEAD` · commit `a1b2c3d`
> **Loại:** Review lần đầu

> ⚠️ Báo cáo dựa trên đọc code, không chạy ứng dụng. Probe là dấu hiệu từ code; kết luận chưa thay UAT và sign-off.

## 1. Tổng quan

| Nội dung | Kết quả |
|---|---|
| Tổng số BR / AC trong scope | 3 / 4 |
| Số tính năng review | 4 |
| Tính năng Đạt / Đạt có điều kiện / Không đạt / NC | 1 / 1 / 1 / 1 |
| Độ phủ BRD (% AC Đạt) | 50% |
| Finding Blocker / Critical / Major / Minor / Improvement | 1 / 0 / 1 / 0 / 0 |
| Số CR (trong đó chặn nghiệm thu theo 6.2) | 0 (0) |
| Số NC | 1 |
| Probe đã kiểm / có dấu hiệu thiếu xử lý | 18 / 5 |
| Defect density (finding / tính năng) | 0.5 |
| **Kết luận** | **Không đạt** (trên phần agent kiểm được) |

## 2. Traceability và đánh giá

### 2.1. BR/AC ↔ code ↔ test

| Mã | Yêu cầu (tóm tắt) | Nơi hiện thực | Test có sẵn | Kết quả | Finding |
|---|---|---|---|---|---|
| AC-ORDERS-001 | Nhân viên gửi đơn → Chờ duyệt | [order.service.ts:31](../../src/orders/order.service.ts#L31) | [order.service.test.ts](../../src/orders/order.service.test.ts) | Đạt | |
| AC-ORDERS-002 | Quản lý duyệt/từ chối, từ chối cần lý do | [approval.service.ts:18](../../src/orders/approval.service.ts#L18) | [approval.service.test.ts](../../src/orders/approval.service.test.ts) | Đạt | F02 (probe) |
| AC-ORDERS-003 | Đơn trên 50 triệu cần giám đốc duyệt | [approval.service.ts:47](../../src/orders/approval.service.ts#L47) | không có | NC | F01 |
| AC-ORDERS-004 | Kế toán chỉ thấy đơn Đã duyệt | [order.controller.ts:22](../../src/orders/order.controller.ts#L22), [order.controller.ts:40](../../src/orders/order.controller.ts#L40) | không có | Không đạt | F03 |

### 2.2. Tiêu chí R01–R17

| Mã | Kết quả | Căn cứ / ghi chú |
|---|---|---|
| R01 Truy xuất BRD | Đạt | 4/4 AC có nơi hiện thực |
| R02 Phạm vi | Đạt | Không thiếu BR, không có code ngoài BRD |
| R03 Mục tiêu nghiệp vụ | Cần người kiểm | Luồng duyệt có trong code; cần demo với PO |
| R04 Luồng nghiệp vụ | Đạt có điều kiện | Luồng duyệt GĐ chờ chốt ngưỡng (F01) |
| R05 Business rules | NC | Ngưỡng 50 triệu trước hay sau VAT (F01) |
| R06 Phân quyền | Không đạt | F03 |
| R07 Dữ liệu | Đạt | Validate DTO, transaction khi tạo đơn |
| R08 Dữ liệu lịch sử | N/A | Không có migration, không đổi schema |
| R09 Báo cáo/thông báo | N/A | BRD không yêu cầu thông báo |
| R10 Tích hợp/API | Đạt có điều kiện | Endpoint duyệt không idempotent (F02) |
| R11 UX/UI | Cần người kiểm | |
| R12 Phi chức năng | Cần người kiểm | Danh sách đơn có phân trang |
| R13 Bảo mật & privacy | Không đạt | IDOR ở chi tiết đơn (F03); audit log duyệt có |
| R14 Chất lượng kỹ thuật | Đạt có điều kiện | Thiếu test cho AC-ORDERS-003, 004 |
| R15 Tài liệu | Đạt | API docs cập nhật endpoint duyệt |
| R16 Vận hành | N/A | Không có cấu hình môi trường mới |
| R17 Nghiệm thu | Cần người kiểm | |

### 2.3. Red-flag Probes (kiểm tĩnh)

| Tính năng | Loại | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|---|
| Tạo đơn | CRUD đơn giản | Có xử lý | Có xử lý | Có xử lý | Có xử lý | Không kết luận được | N/A | N/A | N/A |
| Duyệt đơn (quản lý) | Workflow nhiều bước | Không thấy xử lý | Có xử lý | Có xử lý | N/A | N/A | N/A | Không kết luận được | Không thấy xử lý |
| Duyệt cấp giám đốc | Workflow nhiều bước | Không thấy xử lý | Có xử lý | Có xử lý | N/A | N/A | N/A | Không kết luận được | Không thấy xử lý |
| Xem đơn (kế toán) | Báo cáo / Export | N/A | Không thấy xử lý | N/A | Có xử lý | N/A | Có xử lý | N/A | N/A |

## 3. Findings

| ID | BR/AC | Tính năng | Mô tả | Loại | Severity | SLA | Bằng chứng | Đề xuất | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|
| F03 | AC-ORDERS-004, P2 | Xem đơn (kế toán) | Kỳ vọng: kế toán chỉ thấy đơn Đã duyệt. Thực tế: danh sách có lọc, nhưng `GET /orders/:id` trả mọi đơn theo id | Bug | Blocker | ≤ 1 ngày làm việc | [order.controller.ts:40](../../src/orders/order.controller.ts#L40): `return this.repo.findById(id)` · Tái hiện: đăng nhập role kế toán, mở `/orders/<id đơn Chờ duyệt>` | Lọc theo trạng thái cho role kế toán ở cả endpoint chi tiết | Open |
| F02 | AC-ORDERS-002, AC-ORDERS-003, P1, P8 | Duyệt đơn, Duyệt cấp giám đốc | Kỳ vọng: chỉ đơn Chờ duyệt mới được duyệt. Thực tế: cập nhật trạng thái không kiểm trạng thái hiện tại; bấm 2 lần hoặc 2 người cùng duyệt sẽ ghi 2 lần, đơn Từ chối vẫn duyệt lại được | Bug | Major | ≤ 3 ngày làm việc | [approval.service.ts:24](../../src/orders/approval.service.ts#L24): `order.status = 'APPROVED'; await repo.save(order)` · Tái hiện: 2 tab cùng bấm Duyệt một đơn | Cập nhật có điều kiện `WHERE status = 'PENDING'` hoặc dùng cột version | Open |
| F01 | AC-ORDERS-003 | Duyệt cấp giám đốc | **Cách hiểu 1:** 50 triệu tính trên tổng trước VAT (code đang làm). **Cách hiểu 2:** tính sau VAT. **Impact nếu chọn sai:** đơn 46–50 triệu trước VAT bỏ qua bước giám đốc duyệt | NC | — | Chốt trong 24h (6.1) | [approval.service.ts:47](../../src/orders/approval.service.ts#L47): `if (order.subtotal > 50_000_000)` · BRD BR-ORDERS-003 chỉ ghi "trên 50 triệu" | BA/PO chốt cách tính, cập nhật BRD | Open |

## 4. Kết luận

- **Kết luận đợt review**: Không đạt. Còn 1 Blocker (F03, kế toán xem được đơn chưa duyệt) nên chưa thoả điều kiện pass 7.3.
- **Phải sửa trước Go-live**: F03 (≤ 1 ngày làm việc), F02 (≤ 3 ngày làm việc).
- **CR đề xuất tách backlog**: Không có.
- **Gợi ý biểu mẫu**: chưa áp dụng; sau khi sửa F03, nếu F02 chưa xong mà muốn Go-live thì dùng Form B.
- **Phạm vi chưa review**: middleware xác thực dùng chung ở `src/common/auth/` (ngoài diff), nên P7 không kết luận được.

## 5. Việc cần người kiểm

| # | Việc | Liên quan | Gợi ý cách kiểm |
|---|---|---|---|
| 1 | BA/PO chốt ngưỡng 50 triệu trước hay sau VAT | F01, R05 | Cập nhật BR-ORDERS-003, sau đó re-review |
| 2 | Chạy thật P2 với role kế toán | F03 | Mở URL chi tiết đơn Chờ duyệt bằng tài khoản kế toán |
| 3 | Chạy thật P1, P8 ở màn duyệt | F02 | Bấm Duyệt 2 lần nhanh; 2 quản lý cùng duyệt một đơn |
| 4 | Kiểm P5 (xoá khách hàng đang có đơn) và P7 (token hết hạn khi đang duyệt) | P5, P7 | Ràng buộc nằm ở DB và middleware ngoài diff |
| 5 | Xác nhận Entry Criteria E2–E5, E7 | 3.1 | |
| 6 | Demo R03, R11, R12; UAT và sign-off R17 | R03, R11, R12, R17 | Theo thẩm quyền 11.1 |
```

**Trong chat:**
> Đã ghi `docs/brd-review/2026-12-01-orders.md`. Kết luận: **Không đạt**: 1 Blocker (F03), 1 Major (F02), 1 NC (F01); 6 việc cần người kiểm.

## Ví dụ 2 — Thiếu BRD

**Đầu vào:**
> Dev làm xong module kho rồi, review xem đúng yêu cầu chưa.

**Kết quả:** không tìm thấy `docs/brd/` nào khớp module kho. Skill dừng:
> Không nghiệm thu được vì chưa có BRD cho module kho (không có BR/AC để đối chiếu). Bạn có thể viết BRD trước bằng `nqdev-brd-prd-writer`, hoặc chỉ đường dẫn BRD nếu nằm chỗ khác. Nếu chỉ cần review chất lượng code thì dùng `nqdev-code-review`.

Không ghi file báo cáo.

## Ví dụ 3 — Re-review sau khi dev sửa

**Đầu vào:**
> `/nqdev:nqdev-brd-acceptance-review orders --rereview=docs/brd-review/2026-12-01-orders.md`

**Kết quả:** file `docs/brd-review/2026-12-03-orders-r2.md`. Trích phần Findings:

| ID | BR/AC | Mô tả | Severity | Bằng chứng | Trạng thái |
|---|---|---|---|---|---|
| F03 | AC-ORDERS-004, P2 | Chi tiết đơn đã lọc theo trạng thái cho role kế toán; kiểm lại toàn bộ AC của tính năng (Blocker) | Blocker | `src/orders/order.controller.ts:41`: `findVisibleById(id, user)` | Fixed |
| F02 | AC-ORDERS-002, P1, P8 | Đã cập nhật có điều kiện theo trạng thái; kiểm lại AC dùng chung `approval.service.ts` | Major | `src/orders/approval.service.ts:24`: `update(..., { status: 'PENDING' })` | Fixed |
| F01 | AC-ORDERS-003 | BRD v1.3 chốt "trước VAT", code đã đúng | — | BRD v1.3 BR-ORDERS-003 | Fixed |

Kết luận: **Đạt** trên phần agent kiểm được. Việc cần người kiểm: chạy lại P1, P2, P8; UAT và sign-off. Chuyển các finding sang Closed là việc của người kiểm sau khi test lại.
