# Reference examples — sample plan files

Two fictional examples, not from any real project, illustrating the templates in `SKILL.md`: a **Pre** plan in progress and a **Post** log. Use them to gauge the level of detail; do not copy mechanically. The example bodies are Vietnamese output.

File names live at `plans/<stt>-<YYYY-MM-DD>-<slug>.md` of the working repo; `stt` = highest existing number in `plans/` plus 1. The two examples correspond to `plans/012-2026-01-20-login-rate-limit.md` and `plans/007-2026-01-15-deploy-scripts-refactor.md`.

---

## Example 1 — Pre (plan, in progress)

```markdown
---
mode: pre
type: feature
status: in_progress
priority: high
complexity: medium
impact: high
related_issues: []
related_prs: []
estimated_hours: 6
estimated_md: 0.75
estimated_ai_hours: 4.5
estimated_dev_hours: 1.5
estimate_baseline: []
time_spent_hours: 3.75
time_spent_md: 0.5
completed_date:
assign_tasks: true
assign_opencode: true
---

# Kế hoạch: Thêm rate limit cho API đăng nhập

> **Ngày lập:** 2026-01-20
> **Scope dự kiến:** `src/auth/login.controller.ts`, `src/middleware/`, `config/`

## 1. Bối cảnh

Log tuần trước có nhiều đợt thử mật khẩu hàng loạt vào `POST /auth/login` từ một số IP. API hiện không giới hạn số lần thử. Hệ thống đã có Redis cho session, chưa dùng cho mục đích khác.

## 2. Approach và quyết định đã chốt

- Đếm số lần thử theo cặp IP + username trong Redis (cửa sổ trượt 15 phút), vượt 5 lần thì trả `429` kèm `Retry-After`.
- Đã loại: giới hạn ở reverse proxy, vì cần đếm theo username, proxy không đọc body.
- **Đã chốt với người dùng:** không khoá tài khoản sau nhiều lần sai (tránh bị lợi dụng để khoá tài khoản người khác); ngưỡng 5 lần đặt trong config để đổi không cần deploy code.

## 3. Tiến độ

| # | Bước | Assign | Trạng thái | Bắt đầu | Kết thúc | Delta (phút) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 0 | Phân tích và lập plan | claude | xong | 2026-01-20 08:15 | 2026-01-20 09:00 | 45 | mốc đầu phiên; kết thúc lúc plan được duyệt |
| 1 | Middleware đếm số lần thử bằng Redis | claude | xong | 2026-01-20 09:00 | 2026-01-20 10:00 | 60 | |
| 2 | Gắn vào `POST /auth/login`, trả `429` + `Retry-After` | claude | xong | 2026-01-20 10:00 | 2026-01-20 10:30 | 30 | |
| 3 | Đưa ngưỡng và cửa sổ thời gian vào config | opencode | đang làm | 2026-01-21 09:00 | 2026-01-21 09:30 | 30 | đơn giản: 2 file, theo mẫu config có sẵn; xong khi: build pass và 2 key mới đọc được từ config; dừng chờ DEV chốt tên key config |
| 3 | (tiếp) | opencode | đang làm | 2026-01-21 14:00 | | | đang làm, chưa có mốc kết thúc |
| 4 | Test: vượt ngưỡng, hết cửa sổ, Redis mất kết nối | claude | chưa làm | | | | |
| 5 | Ghi log khi chặn | claude | bỏ | 2026-01-21 09:30 | 2026-01-21 10:00 | 30 | Đã có log chung ở middleware lỗi, không cần thêm |
| 6 | DEV review | dev | đang làm | 2026-01-20 08:50 | 2026-01-20 09:00 | 10 | đọc và duyệt plan; DEV cho 10 phút |
| 6 | (tiếp) | dev | đang làm | 2026-01-21 13:45 | 2026-01-21 14:00 | 15 | review bước 1–2, chốt tên key config; DEV cho 15 phút |
| 7 | Bàn giao: commit, push, MR, tracker | claude | chưa làm | | | | |
| **Tổng** | | | | | | **220** | = 3.75h (0.5 MD) · AI 195 phút · DEV 25 phút · Ước lượng: 6h (0.75 MD) = AI 4.5h + DEV 1.5h · hệ số AI 1 (bảo mật) · không có baseline |

### Giao việc

| # | Agent | Lô | Phụ thuộc |
|---|---|---|---|
| 0 | main | 1 | |
| 1 | main | 1 | |
| 2 | main | 2 | 1 |
| 3 | opencode | 2 | 1 |
| 4 | qa | 3 | 2, 3 |
| 5 | main | 2 | 1 |
| 7 | main | 4 | 1, 2, 3, 4, 5 |

## 4. Risks và Unknowns

- **Risk:** Redis mất kết nối làm chặn toàn bộ đăng nhập → **Mitigation:** lỗi Redis thì cho qua (fail-open) và log cảnh báo.
- **Unknown:** người dùng sau NAT chung một IP có bị chặn oan không → **Plan:** đếm theo IP + username, không chỉ IP.

## 5. Tiêu chí hoàn thành

- Lần thử thứ 6 trong 15 phút trả `429` có `Retry-After`; hết cửa sổ thì đăng nhập lại được.
- Redis lỗi thì đăng nhập vẫn hoạt động.
- Test của bước 4 pass trên CI.

## Nhật ký thay đổi plan

- 2026-01-21: bỏ bước 5 (log khi chặn) — middleware lỗi đã ghi log `429`, thêm nữa là trùng.
```

Matching assignment file, `.claude/assign-tasks/012-2026-01-20-login-rate-limit.jsonl` (not committed):

```json
{"plan":"plans/012-2026-01-20-login-rate-limit.md","step":0,"agent":"main","batch":1,"depends_on":[],"status":"done","started_at":"2026-01-20 08:15","ended_at":"2026-01-20 09:00"}
{"plan":"plans/012-2026-01-20-login-rate-limit.md","step":1,"agent":"main","batch":1,"depends_on":[],"status":"done","started_at":"2026-01-20 09:00","ended_at":"2026-01-20 10:00"}
{"plan":"plans/012-2026-01-20-login-rate-limit.md","step":2,"agent":"main","batch":2,"depends_on":[1],"status":"done","started_at":"2026-01-20 10:00","ended_at":"2026-01-20 10:30"}
{"plan":"plans/012-2026-01-20-login-rate-limit.md","step":3,"agent":"opencode","batch":2,"depends_on":[1],"status":"doing","started_at":"2026-01-21 09:00","ended_at":null}
{"plan":"plans/012-2026-01-20-login-rate-limit.md","step":4,"agent":"qa","batch":3,"depends_on":[2,3],"status":"todo","started_at":null,"ended_at":null}
{"plan":"plans/012-2026-01-20-login-rate-limit.md","step":5,"agent":"main","batch":2,"depends_on":[1],"status":"skipped","started_at":"2026-01-21 09:30","ended_at":"2026-01-21 10:00"}
{"plan":"plans/012-2026-01-20-login-rate-limit.md","step":7,"agent":"main","batch":4,"depends_on":[1,2,3,4,5],"status":"todo","started_at":null,"ended_at":null}
```

---

## Example 2 — Post (log after the work)

```markdown
---
mode: post
type: refactor
status: in_progress
priority: medium
complexity: medium
impact: high
related_issues: []
related_prs: []
estimated_hours:
estimated_md:
estimated_ai_hours:
estimated_dev_hours:
estimate_baseline: []
time_spent_hours: 3.75
time_spent_md: 0.5
completed_date:
assign_tasks:
assign_opencode:
---

# Nhật ký: Gộp 2 script deploy trùng lặp thành 1 script dùng chung

> **Ngày:** 2026-01-15
> **Phạm vi:** `scripts/deploy-staging.sh`, `scripts/deploy-production.sh`, `scripts/lib/`

## 1. Bối cảnh

Hai script deploy được copy từ nhau rồi sửa tay nên lệch nhau: staging thiếu health-check, production thiếu rollback tự động. Phát hiện khi một lần deploy staging fail mà không báo lỗi.

## 2. Công việc đã thực hiện

1. Staging: thêm health-check (lấy từ production). **Giữ nguyên** bước seed dữ liệu mẫu, vì staging cố ý cần dữ liệu demo, không phải điểm lệch.
2. Production: thêm rollback tự động khi health-check fail.
3. Gộp thành `scripts/lib/deploy-common.sh` nhận `--env=staging|production`, thay vì đồng bộ tay 2 file: hai file đã lệch nhau một lần, đồng bộ tay dễ lặp lại lỗi.

## 3. Files đã thay đổi

| File | Thay đổi |
|---|---|
| [scripts/deploy-staging.sh](../scripts/deploy-staging.sh) | Chỉ còn gọi `deploy-common.sh --env=staging` |
| [scripts/deploy-production.sh](../scripts/deploy-production.sh) | Chỉ còn gọi `deploy-common.sh --env=production` |
| [scripts/lib/deploy-common.sh](../scripts/lib/deploy-common.sh) (**Mới**) | Logic deploy dùng chung, tham số hoá phần khác biệt |

## 4. Trạng thái hiện tại

Đã commit `a1b2c3d`, deploy thử staging thành công. **Chưa** chạy thử production, đang chờ cửa sổ bảo trì.

## 5. Việc còn mở

- [ ] Chạy thử deploy production trong cửa sổ bảo trì tiếp theo.
- [ ] Cân nhắc gửi thông báo (Slack/email) khi rollback tự động kích hoạt; hiện chỉ log ra console.

## Tiến độ

| # | Bước | Assign | Trạng thái | Bắt đầu | Kết thúc | Delta (phút) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 0 | Điều tra/phân tích | claude | xong | 2026-01-15 08:20 | 2026-01-15 09:00 | 40 | mốc suy ra, chưa xác nhận: người dùng cho "50 phút từ 08:20", cắt tại 09:00 vì chồng bước 1 |
| 1 | So sánh 2 script, thêm health-check và rollback | claude | xong | 2026-01-15 09:00 | 2026-01-15 10:40 | 100 | |
| 2 | Tách `deploy-common.sh`, chạy thử staging | claude | xong | 2026-01-15 13:30 | 2026-01-15 14:40 | 70 | |
| 3 | Bàn giao: commit, push, MR, tracker | claude | xong | 2026-01-15 14:40 | 2026-01-15 14:55 | 15 | |
| **Tổng** | | | | | | **225** | = 3.75h (225 ÷ 60) = 0.5 MD (3.75 ÷ 8 = 0.47) · Không có ước lượng (nhật ký Post) · Worklog Jira: 4h (chênh +0.25h: người dùng làm tròn lên khi log) |
```

---

## Why both examples are "by the book"

**Common**
- The frontmatter has every field; fields without values stay empty, never deleted. Both are `status: in_progress`, so `completed_date` is empty.
- Delta holds raw minutes; only the Tổng row is converted to hours and rounded to 0.25, and that number equals `time_spent_hours`. MD comes from the rounded hours (÷ 8, rounded to the nearest 0.125, exact halves up), written both in the frontmatter and the Tổng row. Gaps between timestamps (lunch, waiting for review) are not counted.
- **(Tùy chọn)** sections without content are dropped (example 1 drops section 6, example 2 drops sections 6–7).

**Example 1 (Pre)**
- H1 `# Kế hoạch:`; `estimated_hours: 6` rounded to 0.5, the end-to-end total under the AI-works, DEV-reviews model; the Tổng row says "Ước lượng: 6h (0.75 MD)". `time_spent_md: 0.5` because 3.75 ÷ 8 = 0.469, closer to 0.5 than 0.375.
- Row 0 starts at the timestamp recorded at session start (08:15) and ends when the plan was approved (09:00, same as step 1's start). Row 7 (handover) is last, not done yet.
- Row 6 (DEV review) sits right before the handover row, 2 rounds with minutes given by the DEV. The first round overlaps step 0, which is allowed because it is the DEV's own effort. Tổng includes the 25 minutes and splits them: AI 195, DEV 25.
- The 6h estimate is end-to-end, including analysis, DEV review and handover, split into AI 4.5h and DEV 1.5h. `estimate_baseline: []` because no row of `baselines.md` covers login rate limiting, so the Tổng row says `không có baseline`. The work touches login security, so the AI hours are not scaled: `hệ số AI 1 (bảo mật)`.
- Section 2 separates rejected options from **decisions agreed with the user**, so a later session does not propose account locking again.
- The Tiến độ table uses all 4 statuses; the `bỏ` step has a reason and a matching line in Nhật ký thay đổi plan, and its 30 minutes still count in Tổng.
- **Large plan:** only 5 steps and a 6h estimate (below the 10-step, 40h thresholds), but batch 2 runs 3 steps in parallel (condition 3), so `assign_tasks: true` was decided at approval. A smaller plan, e.g. 3 sequential steps with a 2h estimate, gets `assign_tasks: false`: no Giao việc table, no `.jsonl`, work straight from the Tiến độ table.
- **OpenCode assignment** (`assign_opencode: true`, decided at approval): only step 3 meets all four simple-step conditions (2 files, follows an existing config pattern, no design needed, no security/DB/architecture/API), so its Assign is `opencode` with the reason and the completion condition (`xong khi: ...`) in Ghi chú. It is backend with clear rules; any frontend step would stay `claude`. Steps 1 and 2 touch the login flow (security), so they stay `claude`; step 0 and the handover step are always `claude`. The Giao việc Agent column and the `.jsonl` `agent` are also `opencode`; the orchestrator prints an `opencode run` command for the user to run by hand. Step 4 goes to the `qa` subagent but Assign stays `claude`, because `qa` is a subagent of the main agent.
- The Giao việc table is the source of the `.jsonl`: one row per `#` except DEV review (row 6), which is never dispatched; same agent, batch, dependencies. Batch 2 has 3 steps (the maximum) editing different files. Step 4 (test) is in batch 3 because it depends on steps 2 and 3.
- Step 0 in the `.jsonl` is already `done` when the file is generated; step 7 (handover) is in the last batch, depends on every step in the file, and is never assigned to an agent: it is recorded when the user commits, pushes, creates the MR.
- The `.jsonl` matches the Tiến độ table: step 3 was worked twice, so it has a single `doing` row, `started_at` from the first session, `ended_at` `null` because the second session is not finished. Step 5 `bỏ` becomes `skipped`, timestamps kept.
- Step 3 spans 2 sessions: the second row has the same `#`, Bước says "(tiếp)". The in-progress row has no end timestamp, so no Delta yet; waiting time from 09:30 to 14:00 is not counted, except the 15 minutes the DEV really spent reviewing (row 6).

**Example 2 (Post)**
- Assign is `claude` everywhere because the main agent did everything. `assign_tasks` and `assign_opencode` are empty: a Post log records finished work and uses no assignment file.
- H1 `# Nhật ký:`; all estimate fields are empty because the log was written after the work.
- Row 0 has no real timestamps: the user said "50 phút từ 08:20"; the inferred end 09:10 overlaps step 1 (09:00), so it is cut at 09:00, Delta becomes 40, noted clearly. No overlapping timestamps remain.
- Jira logged 4h; the plan keeps the real 3.75h; the difference is noted in the Tổng row.
- Section 2 states both "what" and "why", including the reason for **keeping** the data seed step.
- Section 3 links each file relatively, new files marked **Mới**; section 4 states what is not done; section 5 lists only deliberately deferred work.
