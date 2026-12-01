# Bản tiêu chí review dự án theo BRD (v3.0)

Nguồn tiêu chí của skill. Toàn văn bản v3.0, chuyển sang markdown; bỏ các ô điền tay (ngày ban hành, người ban hành, phạm vi áp dụng). Agent dùng phần nào và bỏ phần nào: xem [agent-scope.md](agent-scope.md).

**Lịch sử thay đổi**
- v1.0: bản gốc (checklist review theo BRD).
- v2.0: bổ sung Entry Criteria, Triage, Backward Compatibility, Evidence DoD, SLA, Re-review, Sign-off, Security, Metrics.
- v3.0: bổ sung Red-flag Probes, Code Freeze Window, Form Waiver/Conditional Pass, Test data hygiene, Rollback demo, Post-Go-live monitoring. Khép kín vòng đời: Trước review → Trong review → Sau review → Sau Go-live.

## Mục lục

1. Mục đích & Phạm vi
2. Nguyên tắc review
3. Điều kiện đầu vào (Entry Criteria) & Code Freeze Window
4. Bộ tiêu chí review chi tiết
5. Checklist review từng tính năng + Red-flag Probes
6. Cơ chế xử lý tranh chấp (Triage & Escalation)
7. Thang đánh giá, phân loại lỗi & SLA
8. Quy trình review (end-to-end)
9. Bộ bằng chứng tối thiểu (Evidence DoD)
10. Re-review & Regression
11. Thẩm quyền Sign-off & Waiver + Biểu mẫu chuẩn
12. Mẫu báo cáo review
13. Metrics cải tiến quy trình
14. Kiểm soát sau review & sau Go-live
15. Phụ lục

## 1. Mục đích & Phạm vi

### 1.1. Mục đích
- Đánh giá các tính năng đã phát triển có đáp ứng đúng BRD không.
- Phát hiện gap, lỗi, rủi ro, điểm cần làm rõ trước nghiệm thu/triển khai.
- Xác nhận mức độ sẵn sàng và thống nhất hành động khắc phục có SLA.
- Tạo bằng chứng phục vụ UAT/sign-off và truy vết sau này.

### 1.2. Phạm vi
- Các tính năng đã phát triển thuộc phạm vi BRD (version đã freeze).
- Đối chiếu BRD → tính năng → test case → bằng chứng kiểm thử.
- Không review toàn bộ code; có thể review mẫu các tính năng trọng yếu.

### 1.3. Ngoài phạm vi
- Đánh giá hiệu năng toàn hệ thống (trừ khi BRD yêu cầu).
- Pentest chuyên sâu (chỉ checklist bảo mật tối thiểu — Mục 4.2).
- Thay đổi yêu cầu mới (đi qua Change Request, không phải review).

## 2. Nguyên tắc review

- Dựa trên bằng chứng: BRD, thiết kế, demo, test case, log, video, ảnh chụp, DB record.
- Phân biệt rõ: Bug / Thiếu yêu cầu / Change Request (CR).
- BRD mơ hồ → ghi "Cần làm rõ (Need Clarification)", không tự suy diễn.
- Mọi tiêu chí Must phải đạt hoặc có waiver được phê duyệt (Mục 11).
- Không tranh luận tại chỗ quá lâu — áp dụng cơ chế park-it (Mục 6).
- Không assign finding thiếu bằng chứng cho Dev (Mục 9).
- Không thay đổi môi trường review trong giờ review (Mục 3.2).

## 3. Điều kiện đầu vào (Entry Criteria) & Code Freeze Window

### 3.1. Entry Criteria — bắt buộc trước buổi review chính thức

| # | Điều kiện | Bằng chứng | Owner |
|---|---|---|---|
| E1 | BRD đã freeze version (ghi rõ version + ngày) | File BRD có version, xác nhận BA/PO | BA/PO |
| E2 | Code đã deploy Staging/UAT ổn định, không crash khi khởi động | Log deploy, health check | Dev/DevOps |
| E3 | Seed data + tài khoản test theo từng Role đã sẵn sàng | Danh sách account/role/data mẫu | Dev/BA |
| E4 | Dev đã chạy Smoke Test Happy Path 100% + gửi danh sách tính năng sẵn sàng review + mã BRD trước buổi họp ≥ 4 giờ | Biên bản smoke test + danh sách feature | Dev |
| E5 | Danh sách known issues Dev tự biết đã gửi trước | File known issues | Dev |
| E6 | Reviewer đã có bảng traceability nháp (BRD ↔ Feature) | File traceability nháp | BA/QA |
| E7 | Test data đã được làm sạch / refresh seed trước đợt review | Xác nhận của Dev/DevOps | DevOps |

Phân loại buổi review:
- **Review chính thức (gating)**: bắt buộc đủ E1–E7. Thiếu → hoãn, không tính vào SLA.
- **Review sớm / Demo giữa kỳ (feedback)**: chỉ cần E2 + E4 (một phần). Không dùng để nghiệm thu.

### 3.2. Code Freeze Window (Đóng băng môi trường review)

Mục đích: bảo vệ tính toàn vẹn bằng chứng — tránh cảnh "lúc nãy em chạy được mà".

- Trong khung giờ review/UAT chính thức: Dev không tự ý deploy lên môi trường review (Staging/UAT — ghi rõ môi trường nào).
- Cửa sổ deploy tối thiểu 2 khung/ngày (ví dụ đầu giờ chiều & cuối ngày), do Tech Lead thông báo trước cho QA/BA kèm release notes ngắn gọn (mã Fxx đã sửa).
- Cửa thoát hiểm — Emergency Hotfix: chỉ áp dụng khi finding là Blocker, cần QA Lead + Tech Lead đồng ý bằng văn bản (chat/ticket), kèm release note ghi rõ Fxx + giờ deploy. Sau hotfix, reviewer re-test đúng finding đó (không bắt buộc chạy lại toàn bộ).
- Ai có quyền mở băng: Tech Lead / DevOps Lead.
- Post-review sync: cuối mỗi ngày review, Dev/DevOps gửi danh sách deploy + mapping Fxx để QA biết cái gì đã thay đổi.

## 4. Bộ tiêu chí review chi tiết

| Mã | Nhóm | Tiêu chí | Cách kiểm tra | Mức |
|---|---|---|---|---|
| R01 | Truy xuất BRD | Mỗi tính năng map được với mã yêu cầu trong BRD | Bảng traceability | Must |
| R02 | Phạm vi | Không thiếu feature trong scope; feature ngoài scope ghi rõ | Danh sách feature + BRD | Must |
| R03 | Mục tiêu nghiệp vụ | Giải quyết đúng mục tiêu/lợi ích trong BRD | Đối chiếu mục tiêu + demo | Must |
| R04 | Luồng nghiệp vụ | Luồng chính, thay thế, ngoại lệ đúng BRD | Test case + demo | Must |
| R05 | Business rules | Công thức, điều kiện, trạng thái, SLA, thứ tự xử lý đúng | Test case + dữ liệu mẫu | Must |
| R06 | Phân quyền | Role/action/data visibility đúng | Test theo từng role | Must |
| R07 | Dữ liệu | Input/output, validation, integrity đúng | Test + DB check | Must |
| R08 | Tương thích dữ liệu lịch sử | Xem chi tiết 4.1 | Test trên DB backup thật | Must |
| R09 | Báo cáo/thông báo | Nội dung + thời điểm đúng | Demo + file xuất | Must/Should |
| R10 | Tích hợp/API | Contract, auth, error handling, retry, idempotency | Test tích hợp | Must |
| R11 | UX/UI | Dễ dùng, nhất quán, thông báo lỗi rõ | Demo + checklist UI | Should |
| R12 | Phi chức năng | Hiệu năng, ổn định, tương thích | Test perf + thiết bị | Must/Should |
| R13 | Bảo mật & privacy | Authn/authz, data protection, audit log, privacy | Checklist 4.2 | Must |
| R14 | Chất lượng kỹ thuật | Code review, unit/integration test, CI/CD, logging | Báo cáo test + pipeline | Should |
| R15 | Tài liệu | User guide, API docs, release notes, traceability | Kho tài liệu | Should |
| R16 | Vận hành | Deploy/rollback, config môi trường, backup, monitoring | Runbook | Must |
| R17 | Nghiệm thu | Acceptance criteria đạt; known issues ghi nhận; sign-off | Biên bản UAT | Must |

### 4.1. Chi tiết R08 — Tương thích dữ liệu lịch sử
- **Hiển thị & thao tác dữ liệu cũ**: bản ghi cũ trước nâng cấp có hiển thị/thao tác bình thường không? Có lỗi Null / sai logic không?
- **Migration script**: có script migrate chưa? Đã chạy trên bản backup DB thật chưa? Thời gian chạy bao lâu (nếu > 30 phút phải có kế hoạch downtime)?
- **Báo cáo & đối soát**: báo cáo cũ (doanh thu, tồn kho, công nợ…) có bị lệch số sau khi thêm field/trạng thái mới không?
- **Performance trên volume thật**: chạy trên data volume tương đương production có đạt ngưỡng không?
- **Rollback data plan**: nếu rollback sau Go-live, dữ liệu mới phát sinh trong thời gian chạy version mới xử lý thế nào?

### 4.2. Checklist bảo mật tối thiểu (R13) — khi có API/role/permission mới
- [ ] Authn đúng (không bypass được)
- [ ] Authz đúng theo role (test IDOR: đổi ID user khác không xem được)
- [ ] Input validation (SQLi, XSS, command injection cơ bản)
- [ ] Không log dữ liệu nhạy cảm (password, token, PII)
- [ ] Audit log cho action quan trọng
- [ ] Rate limit / lockout cho endpoint nhạy cảm (nếu có)

## 5. Checklist review từng tính năng

- [ ] Tính năng thuộc mã yêu cầu nào trong BRD?
- [ ] Actor là ai? Điều kiện kích hoạt là gì?
- [ ] Luồng chính có đúng BRD không?
- [ ] Luồng thay thế/ngoại lệ đã xử lý chưa?
- [ ] Business rules/validation đã đúng chưa?
- [ ] Phân quyền đã đúng chưa?
- [ ] Dữ liệu vào/ra, lưu trữ, tương thích dữ liệu cũ đã đúng chưa?
- [ ] Báo cáo/thông báo/export/import có đúng không?
- [ ] Tích hợp/API xử lý lỗi, timeout, retry thế nào?
- [ ] Thông báo lỗi rõ ràng, dễ hiểu?
- [ ] Đã chạy Red-flag Probes (Mục 5.1) chưa?
- [ ] Có test case và bằng chứng đủ chuẩn (Mục 9) chưa?
- [ ] Known issue/risk nào cần ghi nhận?
- [ ] Trạng thái nghiệm thu: Đạt / Đạt có điều kiện / Không đạt / Need Clarification?

### 5.1. Red-flag Probes — Bộ tình huống "bẫy" bắt buộc thử

Nguyên tắc: không phải probe nào cũng áp dụng mọi tính năng. P1–P3 bắt buộc với mọi tính năng có thao tác ghi dữ liệu. P4–P8 tùy chọn, map theo loại tính năng (xem bảng mapping).

**P1–P3 — Probe bắt buộc**

| # | Probe | Cách thử | Bắt lỗi gì |
|---|---|---|---|
| P1 | Double-submit | Bấm Lưu/Thanh toán/Duyệt liên tiếp 2–3 lần trong 1 giây, hoặc F5 khi đang loading | Idempotency, transaction, race condition → có tạo 2 bản ghi/trừ tiền 2 lần? |
| P2 | Vượt quyền qua URL/API (IDOR) | Copy URL chi tiết bản ghi của User A → đăng nhập User B (cùng/thấp cấp hơn) → dán vào trình duyệt | Authz — có chặn được không? |
| P3 | Ngắt quãng giữa chừng | Đang ở bước 2 của luồng nhiều bước → tắt tab, hoặc đổi trạng thái bản ghi từ tab khác → quay lại bấm Tiếp tục | State management, transaction rollback — báo lỗi rõ hay làm hỏng dữ liệu? |

**P4–P8 — Probe tùy chọn theo tính năng**

| # | Probe | Cách thử | Bắt lỗi gì |
|---|---|---|---|
| P4 | Dữ liệu biên & đặc biệt | Nhập số 0, số âm, số cực lớn, emoji, Unicode (tiếng Việt có dấu, tiếng Trung), ký tự `' " ; <script>` | Validation, encoding, SQLi/XSS cơ bản |
| P5 | Xóa/sửa dữ liệu đã dùng ở nơi khác | Xóa user A đang có đơn hàng, xóa sản phẩm đang trong giỏ | Referential integrity — chặn hay để orphan data? |
| P6 | Timezone & format ngày tháng | Đổi timezone máy/trình duyệt, đổi format DD/MM vs MM/DD | Lỗi ngày tháng — cực phổ biến |
| P7 | Session/token hết hạn | Đăng nhập để đó 30–60 phút, hoặc mở 2 tab rồi logout 1 tab | Session management |
| P8 | Đồng thời (concurrency) | 2 user cùng sửa 1 bản ghi | Optimistic/pessimistic locking — ai thắng? có mất dữ liệu? |

**Bảng mapping Probe theo loại tính năng**

| Loại tính năng | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|
| CRUD đơn giản | ✅ | ✅ | ✅ | ✅ | ✅ | | | |
| Thanh toán / Giao dịch tài chính | ✅ | ✅ | ✅ | ✅ | | | ✅ | ✅ |
| Workflow nhiều bước | ✅ | ✅ | ✅ | | | | ✅ | ✅ |
| Báo cáo / Export dữ liệu | | ✅ | | ✅ | | ✅ | | |
| Phân quyền / Quản trị user | | ✅ | | ✅ | ✅ | | ✅ | |
| Tích hợp API / Đồng bộ | ✅ | ✅ | ✅ | ✅ | | | ✅ | ✅ |

Kết quả probe phải được ghi vào Findings — nếu không sẽ "thử rồi quên".

## 6. Cơ chế xử lý tranh chấp (Triage & Escalation)

### 6.1. Quy tắc Park-it
Khi BA và Dev tranh luận về cách hiểu BRD:
- Nếu sau 3–5 phút không tiến triển → dừng tranh luận tại chỗ.
- Ghi ngay vào Findings với trạng thái Need Clarification (NC).
- Bắt buộc ghi rõ 3 thông tin:
  - **Quan điểm BA**: hiểu thế nào.
  - **Quan điểm Dev**: hiểu thế nào.
  - **Impact nếu chọn sai**: ảnh hưởng nghiệp vụ gì.
- Gán Owner = BA/PO, Deadline = 24h làm việc để chốt phương án.

### 6.2. Nguyên tắc ưu tiên tiến độ (có guardrail)
Điểm bị gắn nhãn Change Request (CR) → tách sang backlog sprint sau, không chặn nghiệm thu các tính năng đúng BRD hiện tại.

**Ngoại lệ — không được tách, phải chặn nghiệm thu**: CR chạm vào
- Happy path của nghiệp vụ cốt lõi;
- Báo cáo tài chính / số liệu đối soát;
- Dữ liệu nhạy cảm (PII, thanh toán);
- Tuân thủ pháp lý.

Mọi quyết định park/tách CR phải có xác nhận bằng văn bản (comment trong ticket hoặc biên bản).

### 6.3. Escalation
- NC quá 24h chưa chốt → escalate PO/PM.
- NC quá 48h → escalate Project Sponsor / Business Owner.

## 7. Thang đánh giá, phân loại lỗi & SLA

### 7.1. Thang đánh giá
- **Đạt**: đáp ứng tiêu chí, có bằng chứng.
- **Đạt có điều kiện**: đáp ứng phần lớn, còn lỗi nhỏ/việc hoàn thiện có deadline.
- **Không đạt**: thiếu/sai yêu cầu quan trọng, ảnh hưởng nghiệp vụ.
- **Need Clarification (NC)**: chưa đủ căn cứ kết luận, chờ BA/PO chốt.
- **N/A**: không áp dụng.

### 7.2. Phân loại lỗi + SLA xử lý

| Severity | Mô tả | SLA fix | Re-review bắt buộc? |
|---|---|---|---|
| Blocker | Không thể nghiệm thu/triển khai | ≤ 1 ngày làm việc | ✅ Bắt buộc đầy đủ |
| Critical | Ảnh hưởng nghiệp vụ nghiêm trọng | ≤ 2 ngày làm việc | ✅ Bắt buộc đầy đủ |
| Major | Ảnh hưởng chức năng chính, phải sửa trước Go-live | ≤ 3 ngày làm việc | ✅ Re-test |
| Minor | Lỗi nhỏ, có thể sửa sau | Sprint hiện tại / backlog | ❌ QA xác nhận self-check |
| Improvement | Đề xuất cải tiến | Backlog | ❌ |

### 7.3. Điều kiện pass đề xuất
- 100% tiêu chí Must đạt hoặc có waiver được phê duyệt.
- Không còn lỗi Blocker/Critical.
- Lỗi Major có kế hoạch khắc phục + sign-off.
- Độ phủ traceability đạt 100% trong scope hoặc có giải trình.
- UAT các luồng trọng yếu đạt.
- Regression pass trên các luồng trọng yếu (Mục 10).

## 8. Quy trình review (end-to-end)

1. Chuẩn bị & kiểm tra Entry Criteria (Mục 3.1) — thiếu → hoãn.
2. Lập traceability BRD ↔ Feature ↔ Test case ↔ Trạng thái.
3. Review tài liệu: phạm vi, mục tiêu, business rules, acceptance criteria.
4. Demo/walkthrough: Dev/BA demo các tính năng đã phát triển.
5. Chạy Red-flag Probes (Mục 5.1) ngay trong buổi demo.
6. Kiểm thử/UAT: test case, dữ liệu, phân quyền, backward compatibility, lỗi.
7. Ghi findings theo Evidence DoD (Mục 9), phân loại severity + SLA (Mục 7).
8. Triage tranh chấp theo Mục 6 (park-it, guardrail CR).
9. Họp chốt: kết luận Đạt/Đạt có điều kiện/Không đạt; lập action plan.
10. Re-review sau khi Dev fix (Mục 10).
11. Sign-off / Waiver theo thẩm quyền và biểu mẫu (Mục 11).
12. Theo dõi findings đến khi đóng 100% (hoặc chuyển backlog có sign-off).
13. Post-Go-live monitoring 24–72h đầu (Mục 14.3).

## 9. Bộ bằng chứng tối thiểu (Evidence DoD)

Quy tắc: finding thiếu bằng chứng theo quy định dưới đây **không** được assign cho Dev — trả lại người log để bổ sung.

### 9.1. Lỗi giao diện / luồng thao tác
- Ảnh chụp màn hình (khoanh vùng lỗi) hoặc video ngắn (< 30s).
- Steps to reproduce (các bước tái hiện).
- Tài khoản/role dùng để tái hiện.
- Môi trường: Staging/UAT + browser/version + thiết bị.
- Mức độ tái hiện: Always / Intermittent (bao nhiêu %?).

### 9.2. Lỗi API / Tích hợp / Dữ liệu
- Request ID / Trace ID.
- Payload đầu vào (đã mask dữ liệu nhạy cảm).
- Mã lỗi trả về: HTTP Status + Response Body.
- Ảnh chụp bản ghi trong DB (nếu liên quan dữ liệu).
- Môi trường + thời điểm xảy ra.

### 9.3. Lỗi báo cáo / số liệu
- File export mẫu (đã mask nếu cần).
- Số liệu kỳ vọng vs số liệu thực tế + công thức đối chiếu.
- Bản ghi DB mẫu chứng minh sai lệch.

## 10. Re-review & Regression

### 10.1. Re-review sau fix
- Blocker / Critical: bắt buộc re-review đầy đủ (không chỉ chạy lại case lỗi).
- Major: re-test case lỗi + regression case liên quan.
- Minor: QA xác nhận self-check của Dev là đủ; nếu QA không đồng ý → nâng Major.
- Improvement: không re-review, chỉ ghi nhận.

### 10.2. Regression scope tối thiểu
Trước khi sign-off phải chạy lại:
- Toàn bộ happy path của các tính năng trọng yếu.
- Các tính năng có chung module/dữ liệu/API với phần vừa fix.
- Báo cáo tài chính / đối soát nếu có ảnh hưởng dữ liệu.
- Phân quyền nếu có thay đổi role/permission.

### 10.3. Điều kiện đóng finding
- Đã có bằng chứng fix (video/ảnh/log).
- Đã re-review theo mức tương ứng.
- Trạng thái chuyển Closed trong công cụ tracking (Jira/Sheet).

### 10.4. Rollback demo (với tính năng có migration/Go-live)
- Trước sign-off, demo rollback trên Staging ít nhất 1 lần.
- Xác nhận: rollback chạy được, thời gian chấp nhận được, dữ liệu không hỏng.
- Kết quả ghi vào biên bản sign-off.

## 11. Thẩm quyền Sign-off & Waiver + Biểu mẫu chuẩn

### 11.1. Thẩm quyền

| Loại quyết định | Người có thẩm quyền | Ghi chú |
|---|---|---|
| Ký Đạt (pass toàn bộ) | PO + QA Lead (+ Tech Lead nếu có) | Bắt buộc có biên bản |
| Ký Đạt có điều kiện | PO + QA Lead | Dùng Form B (Mục 11.3) |
| Waiver tiêu chí Must | Business Owner + PO | Dùng Form A (Mục 11.2) |
| Tách CR sang backlog | PO/PM | Không áp dụng cho ngoại lệ Mục 6.2 |
| Chặn nghiệm thu | QA Lead hoặc Business Owner | Không cần đồng thuận Dev |

Mọi sign-off/waiver phải được lưu bằng văn bản (email, ticket, biên bản) — không chấp nhận thỏa thuận miệng.

### 11.2. Form A — Waiver tiêu chí Must
Dùng khi bỏ qua một tiêu chí BRD. Cần chữ ký Business Owner + PO.

| Trường | Nội dung |
|---|---|
| 1. Nội dung xin miễn trừ | Mã tiêu chí (Rxx) / mã finding (Fxx) chưa đạt + mô tả ngắn |
| 2. Lý do miễn trừ | Vì sao không thể đáp ứng trong đợt này |
| 3. Rủi ro cụ thể nếu waiver | Impact nghiệp vụ + xác suất xảy ra + mức độ nghiêm trọng |
| 4. Biện pháp vận hành bù đắp tạm thời (Workaround) | Ví dụ: xuất file tay từ DB cuối mỗi ngày trong 1 tuần đầu |
| 5. Người giám sát việc khắc phục | Khác Owner thực thi — để tránh tự đặt deadline rồi tự trễ |
| 6. Thời hạn khắc phục dứt điểm + Owner thực thi | Ngày cụ thể + Tên |
| 7. Điều kiện kích hoạt rollback/fallback | Nếu workaround thất bại thì làm gì? Ai quyết định? |
| Chữ ký | Business Owner: ________ Ngày: ____ · PO: ________ Ngày: ____ |

### 11.3. Form B — Conditional Pass (Đạt có điều kiện)
Dùng khi còn finding Major nhưng cho phép Go-live với điều kiện. Cần chữ ký PO + QA Lead.

| Trường | Nội dung |
|---|---|
| 1. Danh sách finding còn tồn | Mã Fxx + mô tả + severity |
| 2. Điều kiện Go-live | Ví dụ: chỉ mở cho nhóm user nội bộ trong 1 tuần đầu |
| 3. Rủi ro chấp nhận | Impact + xác suất + biện pháp giảm thiểu |
| 4. Người giám sát & theo dõi sau Go-live | Tên + kênh liên lạc + tần suất báo cáo |
| 5. Thời hạn đóng finding | Ngày cụ thể |
| 6. Điều kiện rollback | Ngưỡng lỗi/khi nào thì rollback + ai quyết định |
| Chữ ký | PO: ________ Ngày: ____ · QA Lead: ________ Ngày: ____ |

## 12. Mẫu báo cáo review

### 12.1. Tổng quan

| Nội dung | Kết quả |
|---|---|
| BRD version | |
| Ngày review | |
| Người tham gia | |
| Tổng số tính năng review | |
| Số tính năng Đạt | |
| Số tính năng Đạt có điều kiện | |
| Số tính năng Không đạt | |
| Số NC (Need Clarification) | |
| Độ phủ BRD (%) | |
| Số lỗi Blocker / Critical / Major / Minor | |
| Số CR tách backlog | |
| Số Probe đã chạy / Số probe phát hiện lỗi | |
| Kết luận | Đạt / Đạt có điều kiện / Không đạt |

### 12.2. Bảng Traceability

| Mã BRD | Tính năng | Test case | Probe đã chạy | Kết quả | Ghi chú |
|---|---|---|---|---|---|

### 12.3. Danh sách Findings

| ID | Tính năng/BRD | Mô tả | Loại (Bug/CR/NC) | Severity | Bằng chứng (theo Mục 9) | Đề xuất | Owner | SLA | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|
| F01 | | | | | | | | | Open/In-progress/Fixed/Re-review/Closed |

### 12.4. Kết luận & Sign-off
- Điều kiện nghiệm thu:
- Việc cần làm trước Go-live (kèm deadline):
- Rủi ro còn lại + biện pháp bù:
- Waiver/Conditional Pass kèm theo (nếu có): Form A / Form B — mã ___
- Người phê duyệt: BA / PO / QA Lead / Tech Lead / Business Owner.

## 13. Metrics cải tiến quy trình

Đo sau mỗi đợt review để cải tiến, không dùng để "chấm điểm" cá nhân:

| Metric | Công thức | Mục tiêu gợi ý |
|---|---|---|
| Độ phủ BRD | Số BRD có test case đạt / Tổng BRD trong scope | 100% |
| Defect density | Số lỗi / Số tính năng | Theo dõi xu hướng |
| % tính năng pass lần đầu | Số tính năng Đạt ngay lần 1 / Tổng tính năng | Tăng dần |
| Thời gian review trung bình | Tổng giờ review / Số tính năng | Ổn định hoặc giảm |
| Tỷ lệ NC | Số NC / Tổng findings | < 20% |
| Tỷ lệ CR tách backlog | Số CR / Tổng findings | Theo dõi, cảnh báo nếu tăng |
| Thời gian đóng finding trung bình | Σ(thời gian đóng) / Số finding | Trong SLA Mục 7 |
| Tỷ lệ finding thiếu bằng chứng bị trả lại | Số finding trả lại / Tổng finding | Giảm dần |
| Tỷ lệ probe phát hiện lỗi | Số probe có lỗi / Tổng probe đã chạy | Theo dõi — nếu quá thấp, xem lại cách chạy probe |

## 14. Kiểm soát sau review & sau Go-live

### 14.1. Test data hygiene
- Refresh seed data trước mỗi đợt review (đã đưa vào E7).
- Định kỳ (hàng tuần hoặc hàng sprint) làm sạch dữ liệu rác trên Staging/UAT để tránh nhiễu kết quả test lần sau.

### 14.2. Rollback demo
- Với tính năng có migration/Go-live: demo rollback trên Staging trước sign-off (Mục 10.4).
- Kết quả rollback phải được ghi vào biên bản.

### 14.3. Post-Go-live monitoring (24–72h đầu)
- Ai trực theo dõi: ghi rõ tên + kênh liên lạc + ca trực.
- Theo dõi gì: error log, alert, performance, business metrics (số đơn, số giao dịch…).
- Ngưỡng rollback: định nghĩa trước (ví dụ: error rate > X%, số giao dịch lỗi > Y trong 1 giờ).
- Ai quyết định rollback: Tech Lead + PO (hoặc Business Owner nếu ảnh hưởng nghiệp vụ).
- Báo cáo: gửi daily trong 3 ngày đầu, sau đó chuyển về monitoring thường quy.

## 15. Phụ lục

### 15.1. Công cụ & kênh theo dõi findings
- Nơi ghi findings: Jira / Google Sheet / Notion (chọn 1, không phân tán).
- Nhịp cập nhật: Daily standup review findings đang mở; Weekly review tổng thể.
- Ai chủ trì: QA Lead (hoặc PM nếu chưa có QA Lead).

### 15.2. Lưu ý khi áp dụng
- BRD thường không đủ chi tiết như SRS; nếu thiếu → Need Clarification, không tự giả định.
- Dự án nhiều tính năng → có thể review mẫu tính năng trọng yếu + review toàn bộ traceability.
- Mọi kết luận nghiệm thu phải có biên bản sign-off (Mục 11).
- Checklist này sống — cập nhật sau mỗi đợt review nếu phát hiện gap mới.

### 15.3. Checklist nhanh cho người chủ trì buổi review
- [ ] Đã kiểm tra đủ Entry Criteria E1–E7 (Mục 3.1)?
- [ ] Đã thống nhất Code Freeze Window + cửa sổ deploy (Mục 3.2)?
- [ ] Đã có traceability nháp trước buổi họp?
- [ ] Người tham gia đúng vai (BA, Dev, QA, PO/Business)?
- [ ] Đã thống nhất trước: quy tắc park-it + guardrail CR (Mục 6)?
- [ ] Đã chạy Red-flag Probes P1–P3 (và P4–P8 nếu áp dụng) (Mục 5.1)?
- [ ] Findings ghi theo Evidence DoD (Mục 9)?
- [ ] Đã phân loại severity + SLA (Mục 7)?
- [ ] Đã chốt người sign-off/waiver (Mục 11)?
- [ ] Đã thống nhất lịch re-review/regression/rollback demo (Mục 10)?
- [ ] Đã thống nhất kế hoạch Post-Go-live monitoring (Mục 14.3)?

Bản v3.0 khép kín toàn bộ vòng đời: Trước review (Entry + Freeze) → Trong review (Checklist + Probes + Park-it) → Sau review (Evidence + SLA + Re-review + Waiver) → Sau Go-live (Monitoring + Rollback).
