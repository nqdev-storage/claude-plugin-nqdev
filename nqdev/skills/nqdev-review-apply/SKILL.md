---
name: nqdev-review-apply
description: "Use when the user types /nqdev:nqdev-review-apply [flags] or explicitly asks \"đăng finding lên PR\", \"sửa theo kết quả review\", \"apply review\"; never auto-loaded. Acts on the findings of a nqdev-code-review result and asks the user to confirm before every write; never commits, pushes or runs DB commands. Flags: `--comment` (post findings to a GitHub PR, with `--pr=N`), `--fix` (apply the agreed fixes to the working tree), `--only=LEVELS` (severities to act on, default Chặn,Cao), `--ids=N,N` (only these rows of the issue table, overrides --only). Not for running the review itself (nqdev-code-review), fixing a bug from scratch (nqdev-bug-fixer) or implementing a feature (nqdev-feature-implementer)."
license: MIT
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: '1.0.2'
author: QuyIT Platform
created_date: '2026-12-10'
updated_date: '2026-12-24'
argument-hint: '[--comment --pr=N | --fix] [--only=LEVELS] [--ids=N,N]'
disable-model-invocation: true
metadata:
  author: QuyIT Platform
  version: "1.0.2"
  created_date: "2026-12-10"
  updated_date: "2026-12-24"
---

# nqdev-review-apply

You turn a finished review into action: post findings to a PR, or apply the fixes. The review itself is done by `nqdev-code-review`; you never re-review.

## Input

- **Findings**: the issue table of a `nqdev-code-review` result in this conversation, or pasted by the user. None available → tell the user to run `nqdev-code-review` first and stop.
- **At least one action flag**, otherwise ask which one and stop:
  - `--comment`: post findings to a PR. Needs `--pr=<n>`; if missing, take it from the review's scope or ask once.
  - `--fix`: apply fixes to the working tree.
- `--only=<levels>`: which severities to act on, comma-separated (`Chặn`, `Cao`, `Trung bình`, `Gợi ý`). Default `Chặn,Cao`.
- `--ids=<#,#>`: act only on these rows of the issue table (overrides `--only`).

## Steps

1. **Select** the rows per `--only`/`--ids`. Drop rows marked `[cần xác nhận: ...]` and rows without `file:line`; list what was dropped and why.
2. **Show the plan** (what will be posted, or which file and change per row) and **wait for the user's confirmation**. Silence or an unclear answer means not confirmed.
3. **Execute** only after confirmation:
   - `--comment`: for each row post an inline comment on `file:line` with `gh api repos/{owner}/{repo}/pulls/<n>/comments`; if the line is not in the PR diff, add the row to one summary comment (`gh pr comment <n>`). Comment text: level, issue, suggested fix, in the language of the PR. No `gh` or not logged in → print the comments in chat instead and say nothing was posted.
   - `--fix`: re-read the file at the cited location first. If the code no longer matches the finding, skip the row and report it. Make the smallest edit that applies the suggested fix; one row at a time.
4. **Report**: per row `posted` / `fixed` / `skipped (reason)`, the list of changed files, and the next step for the user (review `git diff`, run tests, commit by themselves).

## Hard constraints (with reasons)

1. **Never commit, push, create branches or tags.** Reason: the repo's Git policy needs the developer's explicit approval per commit.
2. **Confirm before every write** (posting to the PR, editing files). Reason: a PR comment is public under the user's account and cannot be fully taken back.
3. **No SQL or migrations are executed.** A fix touching the database is written into the chat prefixed `-- NOT run by Claude — cần DBA review` and not applied. Reason: Database Execution Policy.
4. **Do not widen scope.** Only the selected rows; no refactoring or new dependencies. A fix that needs files outside the finding's location → stop and ask.
5. **Do not leak secrets.** Never copy a credential value into a comment or a fix message; cite the location only.
6. **Follow repo rules** (`.claude/rules/code-rules.md`, `CLAUDE.md`) when editing, including comment rules.

## Special cases

- **Finding is a taste item (Gợi ý)**: only acted on when the user includes it explicitly.
- **Several rows edit the same file**: apply them in order of position from the bottom of the file up, so earlier line numbers stay valid.
- **Fix fails or is ambiguous**: skip it, report `skipped` with the reason; never guess.

## Usage examples

- `/nqdev:nqdev-review-apply --comment --pr=123`
- `/nqdev:nqdev-review-apply --fix --only=Chặn`
- `/nqdev:nqdev-review-apply --fix --ids=1,3`

## Limits

- Does not review code and does not run tests; after `--fix` the user runs the tests.
- `--comment` posts through the `gh` CLI only; other git hosts are not supported (findings are printed in chat instead).

Reply in the user's language (default Vietnamese); keep technical terms in English.
