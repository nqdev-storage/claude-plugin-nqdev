# Acceptance report skeleton

Save to `docs/brd-review/<YYYY-MM-DD>-<module>.md` (re-review: suffix `-r2`, `-r3`). Based on section 12 of [criteria-v3.md](criteria-v3.md), adding R01–R17, Probes and Việc cần người kiểm. Keep all 5 parts in order (the template below is the Vietnamese output); an empty part gets "Không có".

Paths in the report are markdown links relative to the report file (`../../src/...`).

```markdown
# Báo cáo nghiệm thu: <module>

> **Ngày review:** YYYY-MM-DD · **Người review:** <agent / tên người chạy skill>
> **BRD:** [docs/brd/<module>.md](../brd/<module>.md) · version <x.y hoặc "chưa freeze">
> **PRD:** <link hoặc "không có">
> **Phạm vi code:** <diff `<base>...HEAD` / thư mục / MR> · commit `<hash ngắn>`
> **Loại:** Review lần đầu | Re-review của [<báo cáo cũ>](<file>)

> ⚠️ Báo cáo dựa trên đọc code, không chạy ứng dụng. Probe là dấu hiệu từ code; kết luận chưa thay UAT và sign-off.

## 1. Tổng quan

| Nội dung | Kết quả |
|---|---|
| Tổng số BR / AC trong scope | <n> / <n> |
| Số tính năng review | <n> |
| Tính năng Đạt / Đạt có điều kiện / Không đạt / NC | <n> / <n> / <n> / <n> |
| Độ phủ BRD (% AC Đạt) | <x>% |
| Finding Blocker / Critical / Major / Minor / Improvement | <n> / <n> / <n> / <n> / <n> |
| Số CR (trong đó chặn nghiệm thu theo 6.2) | <n> (<n>) |
| Số NC | <n> |
| Probe đã kiểm / có dấu hiệu thiếu xử lý | <n> / <n> |
| Defect density (finding / tính năng) | <x> |
| **Kết luận** | **Đạt / Đạt có điều kiện / Không đạt** (trên phần agent kiểm được) |

## 2. Traceability và đánh giá

### 2.1. BR/AC ↔ code ↔ test

| Mã | Yêu cầu (tóm tắt) | Nơi hiện thực | Test có sẵn | Kết quả | Finding |
|---|---|---|---|---|---|
| BR-<MOD>-01 / AC-<MOD>-01 | <...> | [file.ts:42](../../src/file.ts#L42) | [file.test.ts](../../src/file.test.ts) / không có | Đạt | |
| AC-<MOD>-02 | <...> | không tìm thấy | không có | Không đạt | F01 |

### 2.2. Tiêu chí R01–R17

| Mã | Kết quả | Căn cứ / ghi chú |
|---|---|---|
| R01 Truy xuất BRD | Đạt | <...> |
| R11 UX/UI | Cần người kiểm | |
| R10 Tích hợp/API | N/A | không có API mới |

### 2.3. Red-flag Probes (kiểm tĩnh)

| Tính năng | Loại | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|---|
| <tính năng> | CRUD đơn giản | Có xử lý | Không thấy xử lý | Có xử lý | Có xử lý | Không kết luận được | N/A | N/A | N/A |

## 3. Findings

| ID | BR/AC | Tính năng | Mô tả | Loại | Severity | SLA | Bằng chứng | Đề xuất | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|
| F01 | AC-<MOD>-02 | <...> | Kỳ vọng: <...>. Thực tế: <...> | Bug | Major | ≤ 3 ngày làm việc | [file.ts:88](../../src/file.ts#L88): `<trích ngắn>` · Tái hiện: <role, dữ liệu, thao tác> | <...> | Open |

NC ghi thêm: **Cách hiểu 1**, **Cách hiểu 2**, **Impact nếu chọn sai**; Owner gợi ý BA/PO (Mục 6.1).
Re-review: finding cũ giữ ID cũ, Trạng thái Fixed (kèm bằng chứng code) hoặc Open; finding mới đánh tiếp số.

## 4. Kết luận

- **Kết luận đợt review**: <Đạt / Đạt có điều kiện / Không đạt>, lý do 1–2 câu theo điều kiện pass 7.3.
- **Phải sửa trước Go-live**: <F.. Blocker/Critical/Major, kèm SLA>.
- **CR đề xuất tách backlog**: <F..> (không gồm CR chặn theo 6.2).
- **Gợi ý biểu mẫu**: Form A nếu có tiêu chí Must không đạt cần waiver; Form B nếu còn Major mà muốn Go-live.
- **Phạm vi chưa review**: <module/file chưa đọc và vì sao>.

## 5. Việc cần người kiểm

| # | Việc | Liên quan | Gợi ý cách kiểm |
|---|---|---|---|
| 1 | Chạy thật probe P2 trên <tính năng> | P2, F02 | Đăng nhập user B, mở URL bản ghi của user A |
| 2 | Xác nhận Entry Criteria E2–E5, E7 | 3.1 | |
| 3 | UAT luồng trọng yếu, demo R11/R12 | R11, R12, R17 | |
| 4 | Rollback demo (nếu có migration) | R08, 10.4 | |
| 5 | Sign-off theo thẩm quyền 11.1 | R17 | |
```

## Computation rules

- **Feature result** (7.1), check in order, stop at the first match:
  1. Any AC not implemented or a Blocker/Critical finding → Không đạt.
  2. Any unresolved NC AC → NC.
  3. Major/Minor findings remaining or an AC Đạt có điều kiện → Đạt có điều kiện (matches Form B: Go-live with conditions is still possible with Major remaining).
  4. Every AC Đạt → Đạt.
- **Round verdict** (7.3, on what the agent could check): no Blocker/Critical, no blocking CR, every Must criterion the agent checked is Đạt or N/A → Đạt; only Major/Minor remaining → Đạt có điều kiện; otherwise → Không đạt.
- **BRD coverage** = ACs Đạt / total ACs in scope.
- Skip metrics needing data outside the round (first-pass rate, finding close time).
