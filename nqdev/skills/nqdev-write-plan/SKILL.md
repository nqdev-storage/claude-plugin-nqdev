---
name: nqdev-write-plan
description: "Use when the user types /nqdev:nqdev-write-plan or says \"viết execution plan\", \"lên kế hoạch rồi ghi vào plans\", \"ghi lại kế hoạch\", \"cập nhật trạng thái plan\", \"ghi nhận thời gian làm vào plan\", \"log công việc vừa làm\", \"viết nhật ký công việc\", \"lưu lại những gì vừa làm\", \"save work log\", \"record decision\", \"write execution plan\", or when another process (e.g. the Development Workflow Policy of nqdev-init-agents) requires a plan before coding. Writes an execution plan (before the work) or a work log (after the work) as plans/STT-YYYY-MM-DD-slug.md at the repo root, with a mandatory time estimate, start/end timestamps per task and plan status updates. May proactively suggest one after a notable series of changes, but writes the file only with the user's consent. Not for when the user only wants to discuss a plan in chat, writing a BRD/PRD (nqdev-brd-prd-writer) or estimating (nqdev-requirement-estimator)."
license: MIT
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: '1.16.0'
author: QuyIT Platform
created_date: '2026-11-17'
updated_date: '2026-12-28'
allowed-tools: Read, Glob, Grep, Write, Edit, Bash(git rev-parse:*), Bash(git status:*), Bash(git log:*), Bash(git diff:*), Bash(mkdir:*)
metadata:
  author: QuyIT Platform
  version: "1.16.0"
  created_date: "2026-11-17"
  updated_date: "2026-12-28"
  audience: developers
---

# Plans and work logs (plans/)

Each meaningful unit of work has **one file** in `plans/`, following it from planning to completion. Readers are the agent in a later session or the team: they need to know **what was/will be done**, **why that approach**, **what is still open**.

Section names, table headers and status values below stay in Vietnamese because they are the plan file's output format and other skills (e.g. `nqdev-task-flow`) refer to them by name.

## Two modes

| Mode | When | Use |
|---|---|---|
| **Pre** — plan | Before a complex task with many unknowns, or when a process requires an approved plan before coding | Template Pre |
| **Post** — log | Just finished / paused notable work that has **no** Pre plan | Template Post |

Working from an existing Pre plan → **do not create a new file**, update that file (see *Plan lifecycle*).

## Process

**From the start of the session** (when receiving the task, even before knowing whether a plan will be written): run a command to get the system time at the first tool call, or take the time of the task message, and keep it. If a plan follows, that is step 0's Bắt đầu (see *Ghi nhận thời gian*). Not recording it early leaves only inferred timestamps later.

1. **Locate the target.** Run `git rev-parse --show-toplevel` → write to `<root>/plans/` (create the folder if missing).
   - Not a git repo → use the current working directory and tell the user.
   - No repo filesystem (e.g. Claude.ai chat without a repo) → return the plan content in chat with a proposed file name. Never claim it was written.
2. **Find a related plan.** List `plans/` and grep by topic keywords. A file on the same topic with `status` other than `completed` → update it. None → create a new file, taking `stt` from that same listing (see *File naming*).
3. **Choose the language.** Per the documentation convention in `AGENTS.md`, `CLAUDE.md`, `README`, `CONTRIBUTING`; otherwise the language the user is using (default Vietnamese).
4. **Write content** per the template. Record only facts (files changed, commit hashes, test results). If unknown, write "chưa xác định"; never guess.
5. **Record time** if a plan task was worked on this time, per *Ghi nhận thời gian*. A freshly written Pre plan: only row 0 (analysis and planning) has timestamps; Tổng is computed from it.
6. **Ask before writing** if the agent itself proposes the plan. If the user asked explicitly or a process requires it (e.g. Development Workflow Policy) → write straight away.
7. **Report back** the file path (relative markdown link) and a 1–2 line summary.

## File naming

```
plans/<stt>-<YYYY-MM-DD>-<slug>.md
```

Examples: `plans/001-2026-11-17-auth-token-bugfix.md`, `plans/002-2026-11-18-search-api-refactor.md`.

- **stt** = 3-digit sequence (`001`, `002`, …), **one counter for all of `plans/`** (not reset per day). For a new file: list `plans/`, take the highest number among file names starting with exactly 3 digits then `-`, add 1, zero-pad to 3 digits. No file with `stt` yet → `001`. Beyond `999` use 4 digits (`1000`). Ignore files without `stt` (old files, `cleanup-report-*.md`); never renumber old files unless the user asks.
- **Date** = file creation date: for Pre the planning date, for Post the date the work was done. The file name **never changes** (neither `stt` nor date) when the plan is updated later; the completion date goes in `completed_date`.
- **Slug**: 3–6 lowercase English words joined by `-`, easy to grep (`auth-token-bugfix`, `search-api-refactor`). No `-planning` / `-roadmap` suffix needed since the mode is in `mode`; old files with suffixes remain valid.
- Several **unrelated** jobs → separate files. Never merge into a "daily log".

## Plan lifecycle

```
planning → approved → in_progress → completed
                          ↘ blocked / paused ↗
```

- **Approved** (Pre plans whose process requires approval before work): `status: approved`. Judge whether it is a **large plan** (see *File giao việc*), propose for the user to decide and record `assign_tasks`. Only with `assign_tasks: true` fill the *Giao việc* table and generate the `.jsonl`; small plans work straight from the Tiến độ table. For a large plan, also ask whether to assign simple steps to OpenCode, record `assign_opencode` (see *Giao việc cho OpenCode*) and fill the Assign column. If the process needs no approval, go straight to `in_progress`, no assignment file. Close step 0 now: Kết thúc = the moment the plan is approved or step 1 starts, whichever comes first.
- **Work starts:** `status: in_progress`. Update the Trạng thái column of the *Tiến độ* table (`chưa làm` / `đang làm` / `xong` / `bỏ`) after each step, so the plan always matches real progress.
- **Each time a task is worked:** record Bắt đầu/Kết thúc and Delta in the *Tiến độ* table, then update the Tổng row and `time_spent_hours` (see *Ghi nhận thời gian*).
- **Handover** (commit, push, MR, worklog, ticket transition): record in the handover row at the end of the *Tiến độ* table; Bắt đầu when commit preparation starts, Kết thúc after the last handover action. Each handover round is a "(tiếp)" row.
- **Plan changes significantly during work:** edit Approach / Tiến độ and add a line to *Nhật ký thay đổi plan* (date: what changed, why). If the plan needs approval, ask again.
- **Done or paused:** add a `## Kết quả` section right before *Nhật ký thay đổi plan* (or at the end if that section is absent), structured like sections 2–6 of Template Post. Change `status`, record Kết thúc of the last work session and fill `completed_date` (when `completed`).

## Frontmatter (both modes)

```yaml
---
mode: <pre | post>
type: <bug-fix | refactor | feature | architecture | investigation | other>
status: <planning | approved | in_progress | blocked | paused | completed>
priority: <low | medium | high>
complexity: <low | medium | high>
impact: <low | medium | high>
related_issues: []
related_prs: []
estimated_hours:      # Pre: required, filled at planning (e.g. 4, 0.5 steps). Post: optional
estimated_md:         # = estimated_hours ÷ 8, rounded to 0.125 MD (see Ghi nhận thời gian)
estimated_ai_hours:   # Pre: required. AI part of estimated_hours after the AI factor, 0.25 steps
estimated_dev_hours:  # Pre: required. DEV review part, 0.25 steps; AI + DEV = estimated_hours
estimate_baseline: [] # baselines.md rows used, verbatim and quoted, on one line: ["Simple CRUD (1 entity, list/detail/form)"]; [] = none
time_spent_hours: 0   # total actual time = sum of the Tiến độ Delta column, in hours, rounded to 0.25
time_spent_md: 0      # = time_spent_hours ÷ 8, rounded to 0.125 MD
completed_date:       # YYYY-MM-DD when status = completed
assign_tasks:         # Pre: true = large plan, uses the assignment file; false or empty = work straight from the plan
assign_opencode:      # Pre, only when assign_tasks: true. true = simple steps go to OpenCode; false or empty = no
---
```

Hours and MD are written as numbers (`4`, `1.5`, `0.625`), never with `~`. Empty fields stay empty, never deleted, so all files share one schema and can be filtered with grep (e.g. `grep -l "status: in_progress" plans/*.md`).

## Ghi nhận thời gian

- **Single source:** the *Tiến độ* table. Each work session on a task is one row with `Bắt đầu` / `Kết thúc` (`YYYY-MM-DD HH:mm`, local time) and `Delta (phút)` = Kết thúc − Bắt đầu, raw minutes, **never rounded per row**. The **Tổng** row sums the raw minutes of all rows, then converts to hours in the Ghi chú column; that number is `time_spent_hours`.
- **Round only at Tổng:** total minutes ÷ 60, rounded to the nearest 0.25h; a total > 0 but under 0.25 is still 0.25. Rounding per row accumulates error over many short sessions. **Estimates** (`estimated_hours`) round to **0.5** (30 minutes).
- **MD (man-day) conversion:** hours remain the base unit; MD is derived only from **rounded** hours: MD = hours ÷ 8 (1 MD = 8h), rounded to the nearest **0.125 MD** (= 1h), exact halves round up; hours > 0 giving 0 is written 0.125. E.g. 6h → 0.75; 2.5h → 0.3125 → 0.375; 2h → 0.25; 0.25h → 0.125. `estimated_md` follows `estimated_hours` (empty if empty), `time_spent_md` follows `time_spent_hours`; update MD whenever hours change. Old plans without these 2 fields: add them at the first update.
- **Tasks worked across several sessions** (multiple sessions, waiting for DEV review): each session adds a new row with the same `#`, Bước column "(tiếp)". Waiting time lies outside the timestamp pairs and is not counted. A task's Delta = sum of Deltas of rows with the same `#`.
- **Task `bỏ`:** keep rows that already have Delta and count them in Tổng, since that time was really spent.
- **Step 0 and handover:** a Pre plan's *Tiến độ* table always starts with row `0 | Phân tích và lập plan` and ends with row `N | Bàn giao: commit, push, MR, tracker` (N = the last number; renumber the DEV review and handover rows when steps are added midway). These two rows hold the time before the plan and after coding, so `time_spent_hours` matches the real worklog.
  - Step 0: Bắt đầu = the timestamp recorded at session start (see *Process*); Kết thúc = the moment the plan is approved or step 1 starts, whichever comes first. If the plan is redone or edited after approval, add row `0 | (tiếp)`.
  - Handover: see *Plan lifecycle*. Post logs: row 0 is "Điều tra/phân tích" (only if any), the handover row is recorded if already committed/pushed.
- **DEV review row:** a Pre plan's table always has a row `DEV review` (fixed name) right before the handover row. It measures the DEV's own effort: reading the plan and the diff, trying the result, writing feedback. Waiting time is not counted; the AI's fixes after feedback go to the step they belong to, as "(tiếp)".
  - **Who gives the number:** only the DEV. Ask for it inside the usual confirmation question (see *Ending a work session*), at plan approval and after each review round; an approximate answer is fine. Never derive it from the gap between two messages, which includes waiting. Kết thúc = when the DEV answers, Bắt đầu = Kết thúc − minutes given; note "DEV cho <N> phút". Each round is one row: the first fills the `DEV review` row, later ones are "(tiếp)".
  - **No number:** leave Bắt đầu, Kết thúc and Delta empty, note `chưa đo`, and add `· chưa gồm DEV review` to the Tổng row. Ask once per round, do not insist. No review at all → `bỏ`.
  - **Status:** `đang làm` from the first round, `xong` when handover starts.
  - **Tổng:** includes these minutes, because the estimate is end-to-end too; its Ghi chú splits them: `AI <x> phút · DEV <y> phút` (DEV = the DEV review rows, AI = all other rows). This row may overlap other steps, since it is another person's effort; Tổng is effort, not elapsed time.
- **Inferred timestamps:** with no real timestamps, ask the user. If the user gives only a duration (e.g. "1h30m"), record Delta from it, computing timestamps backward from the nearest real one. Every inferred timestamp is noted in Ghi chú: "mốc suy ra, chưa xác nhận".
- **No overlapping:** an inferred timestamp must not overlap another step's real timestamp. If it does, cut Kết thúc at the next step's Bắt đầu, recompute Delta and note it (e.g. "cắt tại 14:22 vì chồng bước 1, thời lượng người dùng cho: 90 phút").
- **External worklog (Jira...):** the plan is authoritative. When logging work, propose hours from the plan's Delta (per step, or the Tổng row). If the user logs a different number, the plan keeps the real number and the **Tổng** row's Ghi chú adds `· Worklog <hệ thống>: <X>h (chênh <±Y>h: <lý do>)`.
- **Estimate:** `estimated_hours` is required for Pre plans, filled at planning. Post logs without a prior estimate leave it empty. Model: **AI does the work, DEV reviews and gives feedback**; `estimated_hours` is the end-to-end total (analysis and planning, AI work time, DEV review and fix rounds, handover) until handover is complete. Reference baseline: `nqdev-requirement-estimator` (`references/baselines.md`).
- **AI/DEV split and baseline:** a Pre plan splits `estimated_hours` along the same line as the actual time in Tổng, so each part can be compared later.
  - `estimated_dev_hours` = the DEV reading the plan and the diff, trying the result, writing feedback (what the `DEV review` rows measure). `estimated_ai_hours` = everything else: analysis, planning, AI work and self-checks, fixes, handover.
  - Both use 0.25 steps; their sum equals `estimated_hours`, still a multiple of 0.5.
  - With a matching row in `baselines.md`: AI = its computed AI time + Fix bug + planning and handover; DEV = its DEV review. **Testing** (human acceptance) stays out: a plan ends at handover and does not measure it. Copy the row names verbatim into `estimate_baseline`.
  - No matching row (e.g. editing docs or skills), or `baselines.md` cannot be read → estimate from the concrete work, keep `estimate_baseline: []` and write `không có baseline` in Tổng. Never force a loosely related row.
  - Plans created before 1.15.0 and Post logs: these 3 fields may be missing or empty. Never backfill them; a split made after the work is not a forecast.
- **AI factor (0.3):** past plans used far less AI time than estimated, so a Pre plan scales the AI part before filling the fields. DEV hours are never scaled: they have not been measured enough. In this order:
  1. Estimate AI and DEV hours as above.
  2. **Repeated items:** 3 or more items built from one shared pattern, with no new design decision → the first counts its full AI hours, each later one 25%. State the count and the calculation in the plan. Items that differ are not "repeated".
  3. AI + DEV is now 2h or less → stop, factor 1.
  4. Otherwise multiply **all** AI hours (work, Fix bug, planning, handover) by 0.3, then round AI up to a 0.25 step so that AI + DEV is a multiple of 0.5 and not below 2h. E.g. AI 14.5 + DEV 5 → AI 4.35 → 4.5, total 9.5h.
  - **Factor 1 instead of 0.3** when: the AI cannot run or test the result itself; an integration has no docs or test environment; payments or security are involved; or requirements are not settled. Step 2 still applies.
  - **Trace:** the Tổng row always says `hệ số AI 0.3` or `hệ số AI 1 (<lý do>)`, e.g. `(≤ 2h)`, `(bảo mật)`. Plans created before 1.16.0 have no such note: read them as factor 1, never backfill or re-estimate them.
  - Only for plans in `plans/`. Never use it for customer quotes or DEV scheduling, and never edit `baselines.md` to match. Changing the factor is the user's decision, not the agent's.
- **A work session** is one continuous stretch of doing a plan task (analysis, planning, coding, investigating, testing, revising the plan on request, handover). Merely opening the plan to look something up does not count.
- **Starting a task:** record `Bắt đầu` at the current time (from `date`, the message time or a commit). Without grounds, ask directly.
- **Ending a work session** (task done, waiting for review, session over):
  1. Record `Kết thúc` and compute Delta.
  2. Ask the user to confirm or correct, e.g. "Bước 2: 14:00–15:30, 90 phút, ghi nhận vậy nhé?" After a review round, add to the same question: "Bạn review mất khoảng bao nhiêu phút?"
  3. Update the Tổng row (minutes, rounded hours and MD) and set `time_spent_hours`, `time_spent_md` to those numbers.
  - No one to ask (e.g. scheduled session) → record proposed timestamps, Ghi chú "ước lượng, chưa xác nhận".
- **Over estimate:** only record it, never change `estimated_hours` yourself. If the user wants to re-estimate → change `estimated_hours` together with its AI and DEV parts and add a line to *Nhật ký thay đổi plan* (old → new, reason).
- **Old plans** (Tiến độ table without time columns, still with a *Nhật ký thời gian* section or a Todo checklist): on the first update, convert to the new Tiến độ table. If `time_spent_hours` already has a value, add row `0 | Trước khi có mốc thời gian | xong | | | <old hours × 60>` so totals still match (this row replaces step 0), then delete the *Nhật ký thời gian* section. Values like `~X` become `X`.
- **Plans missing the Assign column** (created before 1.11.0): on the first update, add Assign right after Bước; old rows get `claude`, or the Agent column of the Giao việc table if present.
- **Plans missing row 0 or the handover row** (created before 1.10.0) **or the DEV review row** (created before 1.14.0): do not add them on update by yourself; propose in one sentence and add only if the user agrees (inferred timestamps per the rule above).

```markdown
## 3. Tiến độ
| # | Bước | Assign | Trạng thái | Bắt đầu | Kết thúc | Delta (phút) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 0 | Phân tích và lập plan | claude | xong | 2026-01-20 08:30 | 2026-01-20 09:00 | 30 | kết thúc lúc plan được duyệt |
| 1 | <bước 1> | claude | xong | 2026-01-20 09:00 | 2026-01-20 10:30 | 90 | |
| 2 | <bước 2> | claude | xong | 2026-01-20 10:30 | 2026-01-20 10:40 | 10 | dừng chờ review |
| 2 | (tiếp) | claude | xong | 2026-01-21 14:00 | 2026-01-21 14:20 | 20 | sửa theo góp ý |
| 3 | <bước 3> | <claude / opencode / tên người> | chưa làm | | | | |
| 4 | DEV review | dev | đang làm | 2026-01-21 13:45 | 2026-01-21 14:00 | 15 | review bước 2; DEV cho 15 phút |
| 5 | Bàn giao: commit, push, MR, tracker | claude | chưa làm | | | | |
| **Tổng** | | | | | | **165** | = 2.75h (0.375 MD) · AI 150 phút · DEV 15 phút · Ước lượng: 4h (0.5 MD) = AI 3h + DEV 1h · hệ số AI 1 (yêu cầu chưa chốt) · Baseline: Simple CRUD (1 entity, list/detail/form) |
```

## File giao việc (.jsonl)

Dispatch list to assign each plan step to an agent and run in batches (the batch runner: `nqdev-task-flow`, or the main agent). Generated only for **Pre** plans that are `approved` **and** `assign_tasks: true`. Small work does not need it: work straight from the Tiến độ table, timestamps recorded as usual.

- **Large plan** when **at least one** holds:
  1. the Tiến độ table has ≥ 10 steps (excluding step 0, DEV review and the handover step);
  2. `estimated_hours` ≥ 40;
  3. ≥ 2 steps can run in parallel, or a step should go to an agent other than `main`.
- **Who decides:** at plan approval, check the three conditions and propose in one sentence, e.g. "Plan có 12 bước (điều kiện 1) → đề xuất dùng file giao việc. Đồng ý?" or "Không thoả điều kiện nào → chạy thẳng theo plan." The user decides; record it in `assign_tasks`. Thresholds are only for proposing; the user may choose otherwise.
- **Plan changed after approval** (needs re-approval): recheck thresholds. Switching to `true` → fill Giao việc and generate `.jsonl`; switching to `false` → delete the Giao việc table, the `.jsonl` is no longer used.
- **Old plans** without `assign_tasks`: with a Giao việc table treat as `true`, otherwise `false`.

- **The plan is authoritative.** Steps, agents, batches and dependencies are recorded in the plan's *Giao việc* table; timestamps in the *Tiến độ* table. The `.jsonl` only copies the dispatch fields, never descriptions, notes or Approach. If the two disagree or the `.jsonl` is lost → regenerate from the plan.
- **Location:** `<root>/.claude/assign-tasks/<plan file name, .md replaced by .jsonl>`, e.g. `.claude/assign-tasks/012-2026-01-20-login-rate-limit.jsonl`. This folder is **not committed**: on first creation check the repo's `.gitignore`; if missing, propose adding `.claude/assign-tasks/`.
- **One line per step** (each `#` in the Tiến độ table except the DEV review row, which is never dispatched to an agent), one-line JSON, ordered by `step`:

```json
{"plan":"plans/012-2026-01-20-login-rate-limit.md","step":1,"agent":"main","batch":1,"depends_on":[],"status":"done","started_at":"2026-01-20 09:00","ended_at":"2026-01-20 10:00"}
```

| Field | Meaning |
|---|---|
| `plan` | Plan path, relative to the repo root |
| `step` | The `#` in the Tiến độ table |
| `agent` | Executing agent. Choose among agents the tool has; with no suitable agent, `main` (the main agent does it). `opencode` when the Assign column is `opencode` (see *Giao việc cho OpenCode*) |
| `batch` | Batch number from 1. Steps in one batch run in parallel, at most 3 per batch. Two steps editing the same file never share a batch |
| `depends_on` | List of `step`s that must be `done` before this one runs |
| `status` | `todo` / `doing` / `done` / `skipped`, matching `chưa làm` / `đang làm` / `xong` / `bỏ` |
| `started_at`, `ended_at` | `YYYY-MM-DD HH:mm` or `null`. Multi-session steps: `started_at` of the first session, `ended_at` of the last; individual sessions only in the plan |

- **Step 0 and the handover step** are regular `.jsonl` rows, `agent: main`. Step 0 is usually already `done` when the file is generated (`batch: 1`, nothing depends on it). The handover step has `batch` = largest batch + 1, `depends_on` = all other steps in the file; the batch runner **never** assigns it to an agent: it is recorded when the user commits, pushes, creates the MR and updates the tracker.
- **Who writes:** only the orchestrating agent (main thread) writes the `.jsonl` and the plan. Subagents only return results and never edit these two files, to avoid overwrites in parallel runs.
- **Sync:** whenever a step's status or timestamps change, update both the Tiến độ table (per *Ghi nhận thời gian*) and the matching `.jsonl` row in the same turn.
- **No filesystem** (e.g. Claude.ai): return the `.jsonl` content in chat with the plan; never claim it was written.

### Giao việc cho OpenCode

Applies only to plans with `assign_tasks: true` **and** `assign_opencode: true`. Purpose: only simple **backend** steps with clear business rules go to OpenCode; frontend and complex steps stay with the main agent.

- **Who decides:** when approving a large plan, ask once "Giao bước đơn giản cho OpenCode?". The user decides; record it in `assign_opencode`. Plans without this field count as `false`.
- **Simple step** when **all four** hold: (1) edits ≤ 2 files; (2) follows an existing pattern or code; (3) needs no design decision; (4) does not touch security, DB, architecture or public APIs. Missing one makes it a **complex step**, kept for the main agent. Step 0 and the handover step always stay with the main agent.
- **Frontend always stays with `claude`:** a step touching UI (views/templates, CSS, client-side JS, components) is never `opencode`, even if it meets all four conditions. A step mixing frontend and backend is split into two steps, or kept `claude` if it cannot be split.
- **Clear business rules:** a backend step goes to `opencode` only when it points to BR/AC/UC codes in `docs/brd/` or a business rule the user already confirmed. Otherwise keep it `claude`.
- **Propose, then decide:** fill proposals into the Assign column; each `opencode` step gets in Ghi chú a short reason **and** a verifiable completion condition: `đơn giản: 1 file, theo mẫu; xong khi: <điều kiện>` (e.g. build passes, test X passes, endpoint returns what AC-xx says, method Z exists in file Y). A step without a verifiable condition stays `claude`. The user may change any row before approving.
- **Where it is recorded:** the Tiến độ Assign column says `opencode`; the Agent column of the Giao việc table and the `agent` field in `.jsonl` also say `opencode`. All three must match; the plan is authoritative.
- **How it runs:** the orchestrator **never runs** OpenCode itself. It prints a command for the user to run by hand, then waits for the user to report completion before recording Kết thúc (check the result against the step's completion condition in Ghi chú):

  ```bash
  opencode run "Làm đúng bước <step> của plan <đường dẫn plan>. Chỉ sửa file trong phạm vi bước đó, không sửa plan và file .jsonl."
  ```

  Bắt đầu is recorded when the command is printed; Kết thúc when the user reports done (ask if they ran it earlier). Other steps in the batch run as usual.
- **Batch rules unchanged:** two steps editing the same file still never share a batch, even if one is `opencode`.

### Assign column

Every plan's Tiến độ table (Pre and Post) has an **Assign** column stating who does the step: `claude` (the main agent running the plan), `opencode`, or a person's name (`dev` or the name on the DEV review row). Default `claude`. Plans not using OpenCode use only `claude` or a person's name.

## Template Pre — plan before the work

```markdown
<frontmatter, mode: pre, status: planning>

# Kế hoạch: <tiêu đề ngắn mô tả công việc>

> **Ngày lập:** YYYY-MM-DD
> **Scope dự kiến:** <files/modules sẽ thay đổi>

## 1. Bối cảnh
<Vì sao cần làm: vấn đề, yêu cầu. Constraint, assumption đã biết.>

## 2. Approach và quyết định đã chốt
<Phương án chọn; phương án đã loại và lý do; tradeoff đã cân nhắc.
Quyết định đã chốt với người dùng (VD "giữ nguyên X", "chọn Y"), để phiên sau không làm lại.>

## 3. Tiến độ
| # | Bước | Assign | Trạng thái | Bắt đầu | Kết thúc | Delta (phút) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 0 | Phân tích và lập plan | claude | đang làm | <mốc đầu phiên> | | | kết thúc khi plan được duyệt hoặc bắt đầu bước 1 |
| 1 | <bước 1> | <claude / opencode / tên người> | chưa làm | | | | |
| 2 | <bước 2> | <claude / opencode / tên người> | chưa làm | | | | |
| 3 | DEV review | dev | chưa làm | | | | số phút do DEV cho; không có thì ghi `chưa đo` |
| 4 | Bàn giao: commit, push, MR, tracker | claude | chưa làm | | | | bắt đầu khi chuẩn bị commit |
| **Tổng** | | | | | | **<phút>** | = <time_spent_hours>h (<time_spent_md> MD) · AI <x> phút · DEV <y> phút · Ước lượng: <estimated_hours>h (<estimated_md> MD) = AI <estimated_ai_hours>h + DEV <estimated_dev_hours>h · hệ số AI <0.3 / 1 (lý do)> · <Baseline: tên dòng / không có baseline> |

Trạng thái: `chưa làm` / `đang làm` / `xong` / `bỏ` (bỏ thì ghi lý do ở cột Ghi chú). Mốc và Delta: xem *Ghi nhận thời gian*. Dòng 0, dòng DEV review và dòng bàn giao luôn có; DEV review đứng ngay trước dòng bàn giao, dòng bàn giao luôn đứng cuối.

### Giao việc (chỉ plan lớn, `assign_tasks: true`; điền khi plan được duyệt, nguồn để sinh file giao việc)
| # | Agent | Lô | Phụ thuộc |
|---|---|---|---|
| 1 | <agent hoặc main> | 1 | |
| 2 | <agent hoặc main> | 2 | 1 |

## 4. Risks và Unknowns
- **Risk:** <mô tả> → **Mitigation:** <cách xử lý>
- **Unknown:** <chưa rõ gì> → **Plan:** <cách tìm hiểu>

## 5. Tiêu chí hoàn thành
<Điều kiện cụ thể để coi là xong: test pass, hành vi mong đợi, checklist.>

## 6. Câu hỏi / Phụ thuộc (Tùy chọn)
<Cần input từ ai, phụ thuộc task nào, cần review trước khi làm không.>

## Nhật ký thay đổi plan (Tùy chọn)
- YYYY-MM-DD: <đổi gì> — <vì sao>
```

## Template Post — log after the work

```markdown
<frontmatter, mode: post>

# Nhật ký: <tiêu đề ngắn mô tả công việc>

> **Ngày:** YYYY-MM-DD
> **Phạm vi:** <files/thư mục chính bị ảnh hưởng>

## 1. Bối cảnh
<Vì sao làm việc này: vấn đề, yêu cầu, phát hiện ban đầu.>

## 2. Công việc đã thực hiện
<Theo thứ tự các bước. Mỗi bước nêu cả "làm gì" và "tại sao chọn cách này". Luôn ghi:
- Quyết định "giữ nguyên X theo yêu cầu người dùng", để phiên sau không vô tình sửa lại.
- Tradeoff giữa các phương án và lý do chọn.
- Bug/vấn đề phát hiện trong lúc làm, kể cả chưa sửa.>

## 3. Files đã thay đổi
| File | Thay đổi |
|---|---|
| [src/a.ts](../src/a.ts) | <mô tả ngắn> |
| [src/b.ts](../src/b.ts) (**Mới**) | <mô tả ngắn> |

## 4. Trạng thái hiện tại
<Đã commit chưa (kèm hash), đã test/verify chưa, đang chờ gì. Chưa commit thì ghi rõ.>

## 5. Việc còn mở
- [ ] <việc cố ý chưa làm, cần quyết định hoặc để sau>

## 6. Bài học rút ra (Tùy chọn)

## 7. Tham khảo (Tùy chọn)
<Issue, PR, tài liệu, thảo luận liên quan.>

## Tiến độ
| # | Bước | Assign | Trạng thái | Bắt đầu | Kết thúc | Delta (phút) | Ghi chú |
|---|---|---|---|---|---|---|---|
| 0 | Điều tra/phân tích (chỉ khi có) | claude | xong | YYYY-MM-DD HH:mm | YYYY-MM-DD HH:mm | <phút> | |
| 1 | <bước đã làm, khớp mục 2> | <claude / opencode / tên người> | xong | YYYY-MM-DD HH:mm | YYYY-MM-DD HH:mm | <phút> | |
| 2 | DEV review (chỉ khi DEV cho số phút) | dev | xong | YYYY-MM-DD HH:mm | YYYY-MM-DD HH:mm | <phút> | |
| 3 | Bàn giao: commit, push, MR, tracker (nếu đã làm) | claude | xong | YYYY-MM-DD HH:mm | YYYY-MM-DD HH:mm | <phút> | |
| **Tổng** | | | | | | **<tổng phút>** | = <time_spent_hours>h (<time_spent_md> MD) · AI <x> phút · DEV <y> phút (khi có dòng DEV review) |
```

**Filling rules:**
- A **required** section with no content → keep the heading, write "Không có". An **(Tùy chọn)** section with no content → drop it.
- The *Tiến độ* table with time columns is required in both templates; the **Tổng** row always equals `time_spent_hours` and `time_spent_md`.
- Every *Tiến độ* table has the Assign column (see *Assign column*); "(tiếp)" rows record the Assign of that session.
- The *Giao việc* table exists only in the Pre template of a large plan: empty until the plan is `approved`; drop it when `assign_tasks: false` is decided or no approval is needed.
- File paths are always markdown links relative to the plan file (`../src/...`).

## When to write / propose

**Write when** the user asks, a process requires it, or the user agrees to a proposal.

**Propose (ask one question, never write on your own)** right after a series of changes no plan has recorded, with at least one signal:
- 3 or more files changed, or a whole module;
- a bug fix needing multi-step investigation;
- an architecture/design decision or a trade-off worth remembering;
- a survey/analysis of a complex codebase.

**Not needed** for: typos, syntax errors, single renames, changing one string, only running tests / formatting / merging upstream.

## Reference example

Read [`references/example-plan.md`](references/example-plan.md) before writing the first plan in a new repo. The example shows the body's level of detail; frontmatter and headings always follow the templates above.
