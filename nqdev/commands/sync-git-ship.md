---
description: Checks changes, git add, commit (English, conventional style) and push to origin. Blocks committing real data/secrets
argument-hint: "[thông điệp commit gợi ý | --no-push | trống = tự soạn từ diff]"
allowed-tools: Bash(git:*), Bash(ls:*), Bash(grep:*), Bash(sleep:*), Read, Grep
model: haiku
---

# Git commit and push

Input (may be empty): `$ARGUMENTS`  (`--no-push` commits only)

## Step 1. Check status
```bash
git status -sb
git diff --stat
git log --oneline -5
```
- No changes: report "không có gì để commit" and check `git status -sb` for whether the branch is ahead of the remote (if so, ask whether to push).
- On the default branch (`main`/`master`): **never commit directly**; stop and ask to create a new branch.

## Step 2. Safety check before add
Stop and report if the change list (`git status --short`) or diff contains:
- Data/secret files: `.env*` (except `.env.example`), `*.db`, `*.sqlite*`, `*.xlsx`, `*.pem`, `*.key`, password files, `data/`, `backups/` folders.
- Token/secret-like strings (`ghp_`, `github_pat_`, `AKIA`, `-----BEGIN`, `password=`, `api_key`): `git diff | grep -nE '...'` then look at the context.
- Runtime junk: `*.log`, `.next/`, `node_modules/`, temp files in the working folder, files Next edits on its own (`next-env.d.ts`, `tsconfig.json`) that you did not mean to change.
Anything found is **not added**; tell the user and commit only the safe part (or stop if it cannot be separated).

## Step 3. Add
After Step 2, `git add -A`; if some files must be left out, add specific paths one by one. Recheck with `git diff --cached --stat`.

## Step 4. Commit
- English message, first line `type(scope): short description` (feat, fix, docs, refactor, test, chore), under 72 chars; body (if needed) lists the main changes as bullets, stating **why**, not just files. Use `$ARGUMENTS` as the base if it has a suggestion.
- Several unrelated change groups: propose splitting commits; if files are intertwined and cannot split cleanly, use one commit and say so.
- Author name/email come from the repo's `git config user.name/user.email`; if missing, ask, never invent. End the message with the attribution line (Co-Authored-By) per the system's instructions if any. Never put the model name in the commit message.
- Use a HEREDOC: `git commit -F - <<'EOF' ... EOF`. **Never** use `--no-verify`, never `--amend` a pushed commit.
- Hook failure: read the error, fix the cause, re-add and create a new commit.

## Step 5. Push
```bash
git push -u origin <nhánh hiện tại>
```
- Retry only on network errors, at most 4 times with 2s, 4s, 8s, 16s waits. Rejected because the remote is ahead: `git fetch origin <nhánh>` and report, **never** force push; ask whether to rebase or merge.
- Never create or merge a Pull Request unless the user explicitly asks.

## Step 6. Report
One or two sentences: commit hash and title, branch, `git status -sb` after push (in sync with remote or not). List files skipped for safety reasons. Mention that an open PR (if known) picks up the new commit automatically.

Write all user-facing output in Vietnamese; keep technical terms in English.
