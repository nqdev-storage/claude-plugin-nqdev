---
description: Updates the status of plan files in plans/ from the work done (frontmatter status, the Trạng thái line, a dated "Cập nhật" section)
argument-hint: "[tên file plan hoặc từ khóa | trống = tất cả plan trong plans/]"
allowed-tools: Bash(git:*), Bash(ls:*), Bash(date:*), Read, Edit, Write, Grep, Glob
model: haiku
---

# Update plan status

Input (may be empty): `$ARGUMENTS`

Goal: every plan file reflects the real state of the work, based on **evidence** (commits, code, test results, Jira), never guesses.

## Step 1. Find plans
1. Repo root: `git rev-parse --show-toplevel`. Plans live in `plans/*.md` (else `docs/plans/`; if neither, stop and say so).
2. With `$ARGUMENTS`, take only files whose name or content matches; empty means every plan.
3. For each plan, read the head: frontmatter `status` (values in use: `in_progress`, `completed`), the `> **Trạng thái:** ...` line if present, and open items (`- [ ]`, "Còn mở", "Chưa làm").

## Step 2. Gather evidence
- `git log --oneline` since the plan file was last edited (`git log -1 --format=%H -- <file>` then `<hash>..HEAD`), `git status --short`.
- Check each open item against real code/tests (Grep/Read). An item counts as done only when a matching commit or file exists.
- Reuse test results already run in the session (if any). Never rerun heavy tests just to update a plan.

## Step 3. Decide the status
| Situation | Update |
|---|---|
| Everything done, no open items for this plan | `status: completed` |
| Open items remain for this plan | keep `in_progress`, tick `- [x]` exactly the finished items |
| Open items belong to another task/plan | `completed`, state where the rest lives (Jira key if any) |
| No evidence | leave unchanged and write "chưa xác nhận" |

Items the user must do themselves (revoke tokens, publish, test on another machine) are ticked only when **the user has confirmed**; write "theo xác nhận của ... ngày YYYY-MM-DD".

## Step 4. Write to the file
- Edit frontmatter `status`, the `> **Trạng thái:**` line (if any) and checkboxes.
- Append a section `## Cập nhật YYYY-MM-DD (<chủ đề ngắn>)` (date from `date +%F`) with 3 to 8 bullets: what was done, decisions, test results, **remaining work** and **known limitations**. Keep the file's tone and language (usually Vietnamese).
- Never delete old history or rewrite earlier sections. Never add secrets, tokens or real data.

## Step 5. Report
Table `File | Trạng thái cũ -> mới | Việc đã tick | Việc còn mở`. Remind: not committed yet (use `/nqdev:sync-git-ship` or `/nqdev:sync-status`).

Write all user-facing output in Vietnamese; keep technical terms in English.
