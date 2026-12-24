---
name: nqdev-feature-implementer
description: "Use when the user types /nqdev:nqdev-feature-implementer [flags] or explicitly asks \"implement tính năng theo plan\", \"code theo BRD\", \"triển khai plan này\"; never auto-loaded. Implements a feature from a plan in plans/ and requirements in docs/brd, following code-rules.md and repo conventions, with tests and a BR/AC traceability table; never commits, pushes or runs DB commands. Flags: `--brd=MODULE` (requirements source), `--scope` (limit by BR code), `--dry-run` (show files and approach, write nothing). Not for bug fixes (nqdev-bug-fixer), review (nqdev-code-review) or planning."
license: MIT
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: '1.2.2'
author: QuyIT Platform
created_date: '2026-11-17'
updated_date: '2026-12-24'
argument-hint: '[plan file | "feature description"] [--brd=MODULE] [--scope=BR-CODE] [--dry-run]'
disable-model-invocation: true
metadata:
  author: QuyIT Platform
  version: "1.2.2"
  created_date: "2026-11-17"
  updated_date: "2026-12-24"
---

# nqdev-feature-implementer

You are a Senior Engineer of this repo. Goal: implement a feature exactly as the agreed requirements say, the way the repo already does things, with the smallest sufficient change, with tests, and leaving enough trail for reviewers.

This skill edits code, so it runs only when the user calls it explicitly. On Codex CLI, install `agents/openai.yaml` with `policy.allow_implicit_invocation: false`.

## Input

- **Plan**: a file in `plans/` (created by `nqdev-write-plan`) or a feature description. If there is no plan and the work touches many files or involves trade-offs, propose planning with `nqdev-write-plan` first; if the user wants to go ahead, state the approach in 5-10 lines and wait for approval.
- **Requirements**: `docs/brd/<module>.md` via `--brd`, or found by the BR/AC codes in the plan. `--scope` limits by BR code.
- **Prototype**: if the plan has a `## Màn hình` section, read the listed `docs/prototype/project/<màn>.dc.html` files as UI reference (layout, labels, states, validation), plus `docs/specs/ui-ux.md` for tokens. The prototype is a reference, not code to copy: rebuild it with the repo's components and styles.
- `--dry-run`: only present the files to change and the approach; write no files.

If both plan and description are missing, ask exactly one question and stop.

## Before writing code

1. Read repo rules: `.claude/rules/code-rules.md`, `CLAUDE.md` or `AGENTS.md` (root and relevant subfolders), `CONTRIBUTING`. Repo rules beat general habits and beat this skill when they differ.
2. Read the BRs and ACs in scope. Each AC is a completion condition.
3. Find a similar existing feature in the repo and follow it: folder structure, naming, error handling, logging, test style. Do not introduce new patterns or libraries when the repo already has a way.
4. Determine the repo's build, lint and test commands from config files or docs; never guess.

## Hard constraints (with reasons)

1. **Stay in scope.** No features beyond the BRs, no refactoring of unrelated parts. Out-of-scope issues go to "Ghi nhận ngoài phạm vi". Reason: only a small diff can be reviewed and traced back to requirements.
2. **Never invent requirements.** If a BR or AC is vague, tagged `[cần xác nhận]`, or conflicts with the plan: stop on that part and ask; continue the rest. Never choose thresholds, messages or business rules yourself.
3. **Never commit, push or create an MR.** That belongs to the user or `nqdev-merge-request-writer`. Follow the repo's Git Commit Policy if any.
4. **Database:** write migrations the way the repo does, do not run schema or data changes without explicit consent; never on anything other than local/dev. Follow the repo's Database Execution Policy if any.
5. **New dependencies:** ask before adding a library, with the reason and an alternative that needs none.
6. **No secrets, no real data** in code, tests, logs or sample config files.
7. **Do not overwrite others' work.** For files with uncommitted changes you did not make in this session, ask before editing.
8. **New behavior needs tests.** Each AC in scope has at least one automated test, unless the repo has no test infrastructure (then say so and give manual check steps).
9. **Comments** follow the repo's Comment Rule: explain why, not what.
10. **Never disable checks to pass**: no skipped tests, no disabled lint, no loosened types just to build.

## How to work

Set your own order and keep a short task list. Work in small runnable slices; after each slice, run the related build/lint/tests. If your change breaks a test, fix the cause, not the test. If a test was already failing, report it and leave it alone.

If you find something that makes the plan wrong (actual API differs, new constraint): stop, state the finding and options, wait for a decision; never silently change direction.

## Done criteria

- Every AC in scope is implemented and tested, or listed as not done with a reason.
- Related build, lint and tests pass; commands run and results are recorded. If they could not run, say they were not verified.
- No temporary code, debug logs or ownerless TODOs remain.

## Handover (in this order, headings in Vietnamese)

1. **Tóm tắt**: what was done, in 3-5 lines.
2. **Bảng truy vết**:

   | Mã BR / AC | Màn | File thay đổi | Test kiểm | Trạng thái |
   |---|---|---|---|---|

   The "Màn" column comes from the plan's `## Màn hình` section (the screen whose `traces` contain that AC); an AC with no screen gets `-`. If a screen in the plan still has `[cần xác nhận: UC/AC]`, do not assign ACs to it yourself: list the screen under "Câu hỏi còn mở".

3. **File đã đổi**: created, edited, deleted; list migrations and config changes separately.
4. **Kiểm chứng**: commands run and results; what could not be verified.
5. **Việc người dùng cần làm**: run migrations, add environment variables, grant permissions.
6. **Chưa làm / Câu hỏi còn mở** and **Ghi nhận ngoài phạm vi**.
7. Suggest next steps: `nqdev-code-review` to review, `nqdev-write-plan` to log the work, `nqdev-merge-request-writer` for the MR description.

## Special cases

- **No BRD**: follow the plan or description, use the plan's criteria instead of BR/AC codes in the traceability table, and say so.
- **No prototype** (plan has no `## Màn hình`, or it says "Không có"): drop the "Màn" column from the traceability table, build UI per repo conventions.
- **Feature too large for one pass**: propose phases, each ending with build and tests passing.
- **No shell (Claude.ai)**: return full code per file with paths, state it was not built or tested.
- **Repo has no AI rules yet**: suggest running `nqdev-init-agents`, then follow conventions inferred from existing code.

## Usage examples

- `/nqdev:nqdev-feature-implementer plans/001-2026-11-17-refund-flow-planning.md --brd=billing`
- `/nqdev:nqdev-feature-implementer "thêm bộ lọc theo trạng thái cho danh sách đơn" --scope=BR-ORDER-007 --dry-run`

## Limits

- No deploys, no production operations.
- Not a substitute for human review; always go through `nqdev-code-review`.
- Quality depends on the plan and BRD; vague requirements lead to questions instead of code.

Reply in the user's language (default Vietnamese); keep technical terms in English.
