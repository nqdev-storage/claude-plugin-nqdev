---
description: "Runs the full wrap-up flow in order: update plans, update Jira, git commit and push"
argument-hint: "[EPIC-KEY hoặc KEY | --no-push | trống]"
allowed-tools: Bash(git:*), Bash(curl:*), Bash(date:*), Bash(python3:*), Bash(ls:*), Bash(grep:*), Bash(sleep:*), Bash(printenv:*), Read, Edit, Write, Grep, Glob
model: haiku
---

# Wrap up work: plan, Jira, git

Input (may be empty): `$ARGUMENTS`

Run three steps in order, each exactly per its command's instructions. If a step fails or lacks evidence, stop and report; **never** move on to the next step until it is resolved.

Before each step, **read that command's whole instruction file** and follow it, including its safety rules and confirmation points (secret scan, no commits to the default branch, approval before writing to Jira). Never invent steps. The files sit next to this one: `${CLAUDE_PLUGIN_ROOT}/commands/sync-plan-status.md`, `sync-jira-status.md`, `sync-git-ship.md` (standalone install: look in the `commands/` folder holding this command). If unreadable, stop and report.

1. **Plan** per `/nqdev:sync-plan-status` (no arguments unless the user names a file).
2. **Jira** per `/nqdev:sync-jira-status` (pass the epic/issue key if `$ARGUMENTS` has one; if Jira env vars are missing, skip this step, say so and still do step 3).
3. **Git** per `/nqdev:sync-git-ship` (pass `--no-push` if given). Step 1's changes go into the same commit; the commit message covers both the main work and the plan update.

Why this order: the plan must record the Jira key and test results before the commit, and Jira should record the commit after the push (if the hash must be recorded, add a Jira comment after step 3, but ask the user before commenting).

Final report: three lines (plan, Jira, git), each with the result and open items, plus a list of what the user must do themselves.

Write all user-facing output in Vietnamese; keep technical terms in English.
