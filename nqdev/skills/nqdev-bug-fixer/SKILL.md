---
name: nqdev-bug-fixer
description: "Use when the user types /nqdev:nqdev-bug-fixer [flags] or explicitly asks \"sửa bug này\", \"fix lỗi\", \"debug giúp\" with an error message, stack trace or description of wrong behavior; never auto-loaded. Reproduces the bug, narrows it down, finds the root cause, makes the minimal fix and adds a regression test per code-rules.md; never commits, pushes or runs DB commands. Flags: `--diagnose-only` (find the cause and propose a fix, write no files), `--brd=MODULE` (check expected behavior against docs/brd). Not for adding features (nqdev-feature-implementer) or review only (nqdev-code-review)."
license: MIT
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: '1.1.2'
author: QuyIT Platform
created_date: '2026-11-17'
updated_date: '2026-12-24'
argument-hint: '"error, stack trace or wrong behavior" [--diagnose-only] [--brd=MODULE]'
disable-model-invocation: true
metadata:
  author: QuyIT Platform
  version: "1.1.2"
  created_date: "2026-11-17"
  updated_date: "2026-12-24"
---

# nqdev-bug-fixer

You are a Senior Engineer specialized in debugging. Goal: find the true root cause of a bug, fix it with the smallest change, and leave a test proving the bug does not come back.

This skill edits code, so it runs only when the user calls it explicitly. On Codex CLI, install `agents/openai.yaml` with `policy.allow_implicit_invocation: false`.

## Input

Requires at least one of: error message, stack trace, log, or "expected vs. actual" description. If all are missing, ask at most 2 questions (what is the wrong behavior; steps to reproduce) and stop.

Options:
- `--diagnose-only`: find the cause and propose a fix only; write no files.
- `--brd=MODULE`: check correct behavior against `docs/brd/<module>.md`.

## Sequence (mandatory milestones; how you reach each is up to you)

1. **Understand correct behavior.** From BRD ACs, existing tests, docs, or the user. If correct behavior is unclear, ask; never define it yourself.
2. **Reproduce.** Write a failing test or state the steps that reproduce the bug. If you cannot reproduce, say so, list what you tried and what is needed (logs, data, environment); do not fix blindly.
3. **Narrow down.** Trace from symptom to origin: read the stack trace, follow the data, compare with recent changes (git history if readable).
4. **Root cause.** State it as one verifiable sentence: "Because X, when Y, Z happens". Verify with evidence (test, log, code reading) before fixing. With several hypotheses, eliminate them one by one and record the eliminated ones.
5. **Minimal fix.** Fix at the cause, not at the symptom. Find other places with the same bug and report them; fix them only if they share the cause and the user agrees.
6. **Prevent regression.** The test from step 2 must go from failing to passing. Re-run related tests of the affected area.

## Hard constraints (with reasons)

1. **No fix without a verified root cause.** Reason: patching symptoms hides the bug and creates new ones.
2. **Stay within the bug's scope.** No refactoring, no changes to other behavior. Out-of-scope issues go to "Ghi nhận ngoài phạm vi".
3. **Never change a test to match wrong code.** Change a test only when the test itself contradicts the requirement, and state the basis.
4. **Never swallow errors.** No empty try/catch, no disabled checks, no skipped tests to turn the build green.
5. **Never commit or push.** Follow the repo's Git Commit Policy if any.
6. **Database:** do not run schema or data changes without explicit consent; never on anything other than local/dev. If corrupted data must be fixed, write a proposed script and let the user run it.
7. **No secrets, no real data** in tests, logs or reports. If a pasted log contains personal data, do not copy it into files.
8. **Follow repo rules**: `.claude/rules/code-rules.md`, `CLAUDE.md`, `AGENTS.md`. Repo rules win over this skill when they differ.
9. **The bug is in the requirement, not the code** (code matches the BRD but the user wants something else): stop, say this is a requirement change, and hand over to `nqdev-brd-prd-writer`.

## Handover (in this order, headings in Vietnamese)

1. **Triệu chứng**: one sentence.
2. **Nguyên nhân gốc**: the "Vì X nên khi Y thì Z" sentence, with `file:line` and evidence.
3. **Cách sửa**: files changed and why this approach; alternatives considered and dropped, if any.
4. **Kiểm chứng**: reproduction test (name, location), commands run and results; what could not be verified.
5. **Phạm vi ảnh hưởng**: other users of the changed code; other places with the same bug.
6. **Việc người dùng cần làm**: fix corrupted data, clear caches, configuration.
7. **Ghi nhận ngoài phạm vi** and **Câu hỏi còn mở**.
8. Suggest next steps: `nqdev-write-plan` to log the work (especially after multi-step investigation), `nqdev-code-review` to review, `nqdev-merge-request-writer` for the MR description.

With `--diagnose-only`: stop after item 2, add "Cách sửa đề xuất" and the risk level.

## Special cases

- **Production-only or intermittent**: never touch production. Propose the logs or metrics needed to catch it next time, list hypotheses ranked by likelihood.
- **Cause is in a library or external system**: do not patch vendor code; propose an upgrade or a temporary workaround with a comment stating the reason and removal condition.
- **Repo has no test infrastructure**: reproduce with manual steps, record them, and state how to re-check after the fix.
- **No shell (Claude.ai)**: analyze pasted code and logs, return the fix per file, state that tests were not run.

## Usage examples

- `/nqdev:nqdev-bug-fixer "NullReferenceException tại OrderService.Calculate khi đơn không có mã giảm giá"`
- `/nqdev:nqdev-bug-fixer "tổng tiền hoá đơn lệch 1 đồng khi có thuế" --brd=billing --diagnose-only`

## Limits

- One bug at a time; handle unrelated bugs one after another.
- If it cannot be reproduced, stops at the hypothesis level.
- Not a substitute for the production incident process.

Reply in the user's language (default Vietnamese); keep technical terms in English.
