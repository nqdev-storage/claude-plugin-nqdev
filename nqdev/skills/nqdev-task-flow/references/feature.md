# Mode `feature`: new feature

Input: feature description, meeting notes, or the path of an existing BRD (`docs/brd/<module>.md`).

## Steps

Every step stops for approval when done (see SKILL.md, "Approval point").

| Step (`--from`) | Type | Work | Output | Cần duyệt gì |
|---|---|---|---|---|
| `brd` | Call skill `nqdev-brd-prd-writer` | Write or update the module's BRD from the input | `docs/brd/<module>.md` | Is the BRD right: BRs, ACs, scope |
| `estimate` | Call skill `nqdev-requirement-estimator` | Estimate from the approved BRD | Estimate table in the conversation | Settle scope and the MVP part |
| `design` | Handover `nqdev-design-to-artifact` | First ask whether UI design is needed; if so, print the command and stop | `docs/prototype/` | Before: do this step or not. After the user returns: are the screens right |
| `plan` | Do it yourself | Write the plan from the template below, limited to the agreed scope, `status: todo`. File name per `nqdev-write-plan` convention: `stt` is 3 digits, the highest existing in `plans/` plus 1 | `plans/<stt>-<YYYY-MM-DD>-<slug>.md` | Is the plan right: scope, files to change, steps, large or small plan. On approval set `status: approved` and settle `assign_tasks`; for a large plan fill the Giao việc table (agent, batch, dependencies) and generate `.claude/assign-tasks/<tên plan>.jsonl` |
| `code` | Batch run, or Handover `nqdev-feature-implementer` | Check the plan is `approved`. Large plan (`assign_tasks: true`) with a `.jsonl` and a tool with subagents → run batch by batch per SKILL.md *Batch run*, stopping for approval after each batch. Small plan or missing conditions → print the code command and stop | Changes in the repo; `.jsonl` and Tiến độ table with timestamps | After each batch or when the user returns: each step's result, does `git diff --stat` match the plan's scope |
| `test` | Do it yourself | Run the project's test command | Test results | Test results. If tests fail, propose going back to `code` |
| `review` | Call skill `nqdev-code-review` | Review the changes, check against the BRD (and screens in the plan's `## Màn hình` section, if any) | Issue table | Issue table. If Chặn issues remain, propose going back to `code`. Never edit code yourself |
| `mr` | Call skill `nqdev-merge-request-writer` | Draft commit message and MR description | Text in the conversation | Are the commit message and MR description right |
| `ship` | Handover `/nqdev:sync-status` | Print the closing command and stop | Commit | After the user returns: commit exists, workflow ends |

Sample handover commands:

```
/nqdev:nqdev-design-to-artifact <màn hình cần thiết kế, theo docs/brd/<module>.md>
/nqdev:nqdev-feature-implementer plans/<stt>-<YYYY-MM-DD>-<slug>.md
/nqdev:sync-status --no-push
```

After each command, the user returns with `/nqdev:nqdev-task-flow feature --from=<bước kế>`.

## Dấu hiệu đã xong

| Step | Signal |
|---|---|
| `brd` | `docs/brd/<module>.md` exists matching the feature |
| `design` | Screens exist in `docs/prototype/_gen/` with `<!--traces: ...-->` pointing to the module's UC/AC codes, or the "Truy vết màn ↔ UC/AC" table in `docs/specs/ui-ux.md` includes this module. For older prototype sets without `traces`, ask |
| `plan` | A file in `plans/` mentions the feature **and** has `status: approved`. A file still `todo` means awaiting approval, not done |
| `code` | Large plan with `.jsonl`: every row `done` or `skipped`, except the handover row (last). Otherwise: `git status` or `git diff <nhánh gốc>` shows changes outside `docs/` and `plans/` |
| `ship` | No uncommitted changes remain and the branch has new commits |

`estimate`, `test`, `review`, `mr` leave no files; when unsure, ask.

Entering the `code` step (including via `--from=code`) with a plan not `approved`: run no batch, print no code command, go back to plan approval.

## Plan template (`plan` step)

Use the `nqdev-write-plan` skill (bundled with the `nqdev` plugin), but the plan file must still have `status: todo` in the frontmatter to record approval, and a `## Màn hình` section as in the template below. If the skill cannot be loaded (standalone install, or the CLI does not let skills call skills), write per this template (Vietnamese output):

```markdown
---
title: <tên tính năng>
status: todo
created: YYYY-MM-DD
brd: docs/brd/<module>.md
---

# <tên tính năng>

## Mục tiêu
<1-2 câu, kèm mã BR liên quan>

## Phạm vi
- Làm: ...
- Không làm: ...

## Màn hình
- `docs/prototype/project/<màn>.dc.html`: UC-<MODULE>-01, AC-<MODULE>-003

## File dự kiến thay đổi
- `<đường dẫn>`: <việc>

## Các bước
1. ...

## Kiểm thử
- <AC-xxx>: <cách kiểm>

## Rủi ro và câu hỏi mở
- ...
```

List files to change only after reading the code to know they exist; otherwise write `[cần xác nhận]`.

`## Màn hình` section: take it from the `<!--traces: ...-->` line of the screen source (or the "Truy vết màn ↔ UC/AC" table in `docs/specs/ui-ux.md`), only screens in the agreed scope. If the `design` step was skipped or there is no prototype, write "Không có". For screens without `traces`, list the path and write `[cần xác nhận: UC/AC]`.

## `test` step

Take the test command from `.claude/rules/code-rules.md`, `CLAUDE.md`, `AGENTS.md`, then project config files (`package.json` scripts, `*.sln`, `pyproject.toml`...). If it cannot be determined, ask for the command. Never install dependencies yourself, never run tests needing a real database.
