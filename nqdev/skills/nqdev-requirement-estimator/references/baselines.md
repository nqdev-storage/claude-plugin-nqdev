# Baselines & Adjustment factors

The only source of numbers for estimates. Unit: **hours, rounded to 0.5 (30 minutes)**. Numbers are experience-based starting points, not measurements; calibrate with the team's real data (see "Calibration").

## Estimate model

**AI does the work, DEV reviews and gives feedback.** Each row has these columns, all end-to-end time until an item is ready to merge (the baseline tables below only give AI and DEV; their Tổng is AI + DEV before any rule here):

| Column | Includes |
|---|---|
| **AI** | AI reads context, writes code, tests, docs, runs build/tests, fixes its own errors, reworks per each feedback round, plus the **QA Agent** step (checks the code, runs integration tests, reports in chat). Shown as wall-clock **time** after parallel steps (see "Per-row computation") |
| **DEV review** | DEV reads the QA Agent report, comments, re-approves. **= 50% of the DEV column in the baseline tables** (the QA Agent replaces DEV reading the diff and trying it) |
| **Tổng DEV** | AI (time) + DEV review |
| **Fix bug** | Fixing bugs found in testing: **20% of Tổng DEV**, per row |
| **Testing** | Human QA/UAT (acceptance testers): **30% of Tổng DEV**, per row; does not include the QA Agent's testing |
| **Tổng** | Tổng DEV + Fix bug + Testing (+ Research / Thiết kế when the estimate has them) |

Standard assumptions (restate in each estimate's Assumptions; change when different):
- The AI is a coding agent running in a repo with working build and tests; AI hours are real wall-clock waiting time, not compute time.
- DEV is senior, knows the codebase, reviews each small change; DEV time spent waiting for the AI is not counted in the DEV column.
- BRD/PRD and acceptance criteria are approved.
- On average 1 feedback round for regular items, 2 rounds for business logic or integrations; each round is already in the numbers.
- Inside one row, work items in the same step run in parallel (several agents); steps run one after another. Independent modules can also run in parallel, but DEV still reviews each part.

The tables below are baselines before context factors, before the QA Agent step and before halving the DEV column.

## Setup & Auth

| Task | AI | DEV review | Tổng |
|---|---|---|---|
| Greenfield setup: repo, basic CI/CD, DB schema + migrations, Docker + deploy script, simple JWT login | 3–6 | 3–5 | 6–11 |
| Simple JWT login (standalone, not part of setup) | 1.5–3 | 2–3 | 3.5–6 |
| SSO + role-based permissions | 4–8 | 5–8 | 9–16 |

Avoid double counting: if the "Greenfield setup" row is used, do not add JWT login.

## Data features (CRUD and add-ons)

| Task | AI | DEV review | Tổng |
|---|---|---|---|
| Simple CRUD (1 entity, list/detail/form) | 1.5–2.5 | 1.5–2.5 | 3–5 |
| CRUD + validation + business logic | 3–5 | 3–4 | 6–9 |
| CRUD + search/filter/sort + pagination | 3–5 | 2.5–4 | 5.5–9 |
| Add-on: DB-level search/filter/sort (on existing CRUD) | 1.5–3 | 1.5–2.5 | 3–5.5 |
| Add-on: dedicated search engine (Elasticsearch...) | 4–7 | 3–5 | 7–12 |
| Add-on: file upload (images, PDF) | 2–3.5 | 2–3 | 4–6.5 |
| Add-on: CSV or Excel import/export | 2–4 | 2–3.5 | 4–7.5 |
| Add-on: XML import/export | 2.5–4.5 | 2.5–4 | 5–8.5 |
| Add-on: audit log + history | 2.5–4 | 2.5–4 | 5–8 |
| Add-on: rollback/restore (on audit log) | 1.5–2.5 | 1.5–2.5 | 3–5 |

## UI

| Task | AI | DEV review | Tổng |
|---|---|---|---|
| Dashboard + stats cards | 1.5–3 | 1.5–2.5 | 3–5.5 |
| Dashboard + charts | 3–5 | 2.5–4 | 5.5–9 |
| Tree view / hierarchy navigation | 2–3.5 | 2–3 | 4–6.5 |
| Diff viewer (side-by-side) | 3–5 | 3–4.5 | 6–9.5 |
| Rich text editor | 2–3.5 | 2–3.5 | 4–7 |
| Drag-and-drop | 2.5–4 | 2.5–4 | 5–8 |
| Responsive mobile (not planned from the start) | +20% of FE | +20% of FE | |
| Multi-language (i18n) | +10–15% of FE | +10–15% of FE | |

## Integrations & advanced

| Task | AI | DEV review | Tổng |
|---|---|---|---|
| REST integration with an external service | 3–6 | 3–5 | 6–11 |
| WebSocket / real-time (with reconnect, conflict, fallback polling) | 6–10 | 5–8 | 11–18 |
| Email notification | 2–3.5 | 2–3 | 4–6.5 |
| Push notification | 2.5–4.5 | 2.5–4 | 5–8.5 |
| Slack / Teams webhook | 1.5–2.5 | 1.5–2 | 3–4.5 |
| Multi-channel notification (email + push + chat) | 3–5 | 3–4.5 | 6–9.5 |
| PDF report | 3–5 | 3–4 | 6–9 |
| Background jobs / queue | 3–5.5 | 3–5 | 6–10.5 |
| Git integration | 4–7 | 4–6 | 8–13 |
| Payment gateway (indicative, confirm per provider; DEV reviews closely, use sandbox) | 6–10 | 6–10 | 12–20 |

AI/ML: no baseline. Treat as R&D, estimate separately with a wide range and say so.

## QA

| Item | How to compute |
|---|---|
| Fix bug (per row) | 20% of the row's Tổng DEV |
| Testing = QA + UAT (per row; automated tests written by AI and the QA Agent are already in the AI column) | 30% of the row's Tổng DEV |
| Coverage requirement > 80% | +15% of Dev |
| E2E tests (Cypress/Playwright) | +10–15% of Dev |
| Performance testing | AI 2–4, DEV review 3–5, Total 5–9 hours |

## Context factors (apply to the stated column)

Default single values (use these; the user may override, state it in Assumptions). Apply to the AI work (công) and to the baseline DEV column **before** halving DEV and before the QA Agent step.

| Situation | Adjustment |
|---|---|
| Money or security (payments, credentials, permissions) | + 40% DEV column |
| Undocumented integration (no API docs or test env) | + 50% AI column, + 30% DEV column |
| BRD/AC not finalized or changing often (extra fix rounds) | + 30% both columns |
| Backward compatibility | + 12.5% both columns |
| Reviewing DEV is junior or new to the codebase | × 1.3–1.5 DEV column |
| No environment where the AI can self-test | + 50% DEV column |
| Multiple environments (Dev/Test/Staging/Prod) | + 1–3 hours DEV column |

## Rounding

- Every hour value is a multiple of 0.5. Round to the nearest 0.5; a tie (x.25, x.75) goes up.
- Splitting a row into work items: work in 0.5-hour units; give each item the floor of its share, then hand the leftover units to the items with the largest remainders (ties: table order). Items always sum exactly to the AI work. An item that gets 0 is left out of the note.

## Work items per task type

Each row's AI work (after factors) is split into work items by task type. Labels are output labels (Vietnamese); the number in `[...]` after each type is the step of each item, in the same order.

| Type | Work items (share) | Steps |
|---|---|---|
| crud | Migration + truy vấn .25 · API CRUD .40 · Unit test .35 | [1,2,3] |
| logic | Migration + truy vấn .15 · API + validation .25 · Logic nghiệp vụ .35 · Unit test (ca biên, ca lỗi) .25 | [1,2,2,3] |
| search | Truy vấn lọc/sắp xếp + phân trang .40 · API danh sách .30 · Unit test .30 | [1,2,3] |
| es | Mapping index + indexer khử trùng .40 · API tìm kiếm, lọc theo quyền truy cập .30 · Test dựng lại index .30 | [1,2,3] |
| io | Đọc/ghi file, kiểm định dạng .40 · Báo lỗi từng dòng .30 · Test file mẫu .30 | [1,2,3] |
| audit | Ghi nhật ký chỉ thêm .40 · API xem lịch sử .30 · Unit test .30 | [1,2,3] |
| dash | Truy vấn số liệu .50 · API thẻ thống kê .25 · Test .25 | [1,2,3] |
| chart | Truy vấn tổng hợp .40 · API số liệu biểu đồ .30 · Test số liệu khớp .30 | [1,2,3] |
| email | Mẫu email + gửi qua dịch vụ .50 · Thử lại khi lỗi .20 · Test .30 | [1,2,3] |
| multi | Quy tắc kích hoạt .30 · Gửi đa kênh .40 · Chống gửi trùng + test .30 | [2,2,3] |
| job | Job nền + khoá chống chạy song song .30 · Logic xử lý theo lô .35 · Chống chạy trùng (ghi lượt chạy) .15 · Test .20 | [1,2,2,3] |
| rest | Client gọi bên ngoài (timeout, retry) .35 · Ánh xạ dữ liệu / mã lỗi .25 · Xử lý lỗi, timeout ≠ thành công .15 · Test với bản giả .25 | [1,2,2,3] |
| auth | Luồng đăng nhập/đăng ký .45 · Bảo mật (khoá, hash, token) .30 · Test .25 | [2,2,3] |
| role | Mô hình quyền .30 · Kiểm quyền trên API .35 · Test ma trận quyền .35 | [1,2,3] |
| pay | Nhận webhook + kiểm chữ ký .30 · Cộng tiền + ghi sổ một giao dịch .35 · Khử trùng giao dịch .15 · Test sandbox, ca trùng .20 | [2,2,2,3] |
| generic (derived) | Dựng nền .30 · Code .40 · Test .30 | [1,2,3] |

Steps: **1** foundation · **2** API and logic (parallel) · **3** test · **4** QA Agent. Tests never run in parallel with code (a deliberately cautious choice).

Baseline row → type: Simple CRUD → crud · CRUD + validation + business logic → logic · CRUD + search/filter/sort → crud + search · DB-level search add-on → search · Search engine → es · File upload, CSV/Excel/XML import/export → io · Audit log → audit · Rollback/restore → logic · Dashboard stats → dash · Dashboard charts → chart · Email notification → email · Multi-channel notification → multi · Background jobs → job · REST integration, Slack/Teams webhook → rest · Simple JWT login → auth · SSO + roles → auth + role · Payment gateway → pay. Anything else (setup, UI rows, WebSocket, PDF, push, Git integration...) → generic, and the note says "tự suy ra".

A row that combines several types: split the AI work equally between the types, then split each part by that type's shares; round across all items of the row together. Items with the same step number run in parallel, whatever their type.

## QA Agent

- QA Agent = 25% of the row's AI work (after factors), rounded to 0.5, minimum 0.5. It is counted in the AI column and runs as step 4.
- It replaces DEV reading the diff and trying it, so **DEV review = 50% of the baseline DEV column** (after DEV factors), rounded to 0.5, minimum 0.5.
- Testing (human acceptance) does **not** include the QA Agent's testing.

## Per-row computation (default)

1. Pick the baseline row(s); use the high end of each range for the note (the low end is computed the same way).
2. Apply context factors to AI work and to the baseline DEV column; round.
3. DEV review = 50% × DEV; round.
4. Split AI work into work items by type (Rounding).
5. QA Agent = 25% × AI work; round.
6. AI work total (công) = AI work + QA Agent.
7. AI time = Σ over steps 1–3 of the largest item in the step + QA Agent.
8. Tổng DEV = AI time + DEV review.
9. Fix bug = 20% × Tổng DEV; Testing = 30% × Tổng DEV; round each.
10. Tổng = Tổng DEV + Fix bug + Testing.

Check per row: largest single item ≤ AI time ≤ AI work total; items sum exactly to AI work. DEV review and QA Agent are effort, never reduced by parallel steps.

Row note (in the "Ghi chú" of the row; high end, or the single value when one is used):

```text
Hệ số: <name +x%> (or "không")
Đầu việc: Migration + truy vấn 1h · API + validation 1,5h · Logic nghiệp vụ 1,5h · Unit test (ca biên, ca lỗi) 1h · QA Agent: check code + test tích hợp + báo cáo in-chat 1,5h
Bước: B1 Migration + truy vấn 1h → 1h | B2 API + validation 1,5h ‖ Logic nghiệp vụ 1,5h → 1,5h | B3 Unit test 1h → 1h | B4 QA Agent 1,5h
Công AI (tổng): 6,5h; chạy song song còn 5h
```

## Options (only when the user asks)

| Option | Rule |
|---|---|
| Low end | Use the low end of every range (baselines and factor ranges) for every row: one value per cell instead of low–high. Say "Dùng mức thấp của khoảng cho mọi dòng (theo yêu cầu)" in Assumptions |
| Unit MD | MD = hours / 8, at most 3 decimals, trailing zeros dropped (0.25, not 0.250). Compute in hours first, convert at the end; rounding gap per row ≤ 0.05 hours |
| Google Sheet | Read `sheet-export.md` |

## Formula

- Per row: Tổng DEV = AI (time) + DEV review; Fix bug = 20% × Tổng DEV; Testing = 30% × Tổng DEV; Tổng = Tổng DEV + Fix bug + Testing. Round every cell to the nearest 0.5.
- Totals = the sum of each column over all rows (sum the rounded row values; do not recompute from the totals).
- In a Google Sheet the same shares are formulas on unrounded cells, so a sheet total may differ from the chat total by up to 0.25 hours per row.
- No PM row, no conversion to weeks.
- Feasibility check (with a deadline or fixed team): DEV hours needed = Σ DEV review + Σ Fix bug + Σ Testing (Fix bug counted in full, a cautious choice); DEV hour budget = number of DEVs × 24 hours/week × weeks until the deadline (24 is the default review time, the rest is meetings and other work; adjust per team and state it in Assumptions). If DEV hours needed exceed the budget, it is not feasible. The AI column is not part of this comparison, since AI can run in parallel; only warn when AI hours far exceed the available calendar time.
- Reference run (eSMS V3, 9 BRDs, low end + MD, under the 6.0.0 rule of QA/UAT 17.5%): parallel steps cut AI from 910 to 771 hours; total from 189.506 to 169.086 MD.

## Worked example

Internal warehouse web app, 2 senior reviewing DEVs, greenfield, no factors. Baselines → computed (low–high):

| Module | Type | Baseline AI / DEV | AI (time) | DEV review | Tổng DEV | Fix bug | Testing | Tổng |
|---|---|---|---|---|---|---|---|---|
| Setup (includes JWT) | generic | 3–6 / 3–5 | 4–7.5 | 1.5–2.5 | 5.5–10 | 1–2 | 1.5–3 | 8–15 |
| Product CRUD with validation | logic | 3–5 / 3–4 | 3–5 | 1.5–2 | 4.5–7 | 1–1.5 | 1.5–2 | 7–10.5 |
| CSV import | io | 2–4 / 2–3.5 | 2.5–5 | 1–2 | 3.5–7 | 0.5–1.5 | 1–2 | 5–10.5 |
| Dashboard stats cards | dash | 1.5–3 / 1.5–2.5 | 2–4 | 1–1.5 | 3–5.5 | 0.5–1 | 1–1.5 | 4.5–8 |
| **Total** | | | **11.5–21.5** | **5–8** | **16.5–29.5** | **3–6** | **5–8.5** | **24.5–44** |

Product CRUD, high end: AI work 5 → Migration + truy vấn 1 · API + validation 1.5 · Logic nghiệp vụ 1.5 · Unit test 1; QA Agent 25% × 5 = 1.25 → 1.5; AI work total 6.5; time 1 + max(1.5, 1.5) + 1 + 1.5 = 5; DEV 4 × 50% = 2.

Setup, high end: Tổng DEV 10 → Fix bug 20% = 2, Testing 30% = 3, Tổng 15. **Total 24.5–44 hours.**

Feasibility (if deadline is 1 week): DEV hours needed = 5–8 + 3–6 + 5–8.5 = 13–22.5; DEV budget = 2 × 24 × 1 = 48. Feasible.

## Calibration

These numbers are starting points. After each finished plan, compare `estimated_hours` with `time_spent_hours` (skill `nqdev-write-plan`) and adjust baselines to match the real speed of the team and the AI tools in use.

## Commonly underestimated traps

- "Simple login": add forgot password, session, remember me, security headers; DEV must scrutinize the security part.
- "Show data from an API": add error/loading/empty states, pagination, caching.
- "Real-time": add reconnect, conflict resolution, fallback.
- "Permissions": each new role brings more tests, edge cases and DEV review time.
- "Export Excel/PDF": add formatting, pagination, performance on large datasets.
- AI writes fast but DEV review does not speed up as much: business logic, data migration, third-party integrations and security need close review, so the DEV column hardly shrinks.
- The AI cannot self-verify without a test environment or API docs: DEV must test by hand, so add the matching factor.
