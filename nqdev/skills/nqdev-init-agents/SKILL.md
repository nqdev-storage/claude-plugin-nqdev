---
name: nqdev-init-agents
description: 'Use when the user types /nqdev:nqdev-init-agents [flags] or asks "init agents", "tạo CLAUDE.md", "setup rule cho AI trong repo", "khởi tạo rule/agent cho dự án". Creates CLAUDE.md, .claudeignore, .claude/rules/code-rules.md, draft/ and plans/, never overwriting existing files. Flags: `--sub-claude`/`--hierarchical-claude` (layered CLAUDE.md), `--no-hierarchical-claude`, `--claude-depth=N` (1-15, default 2), `--claude-dirs=a,b`, `--rtk`/`--no-rtk` (.rtk/), `--opencode` (OpenCode config, .env). Not for a codebase-summary CLAUDE.md (built-in /init) or feature work (nqdev-task-flow).'
license: MIT
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai (no shell, so print file contents in chat for the user to save)
version: "1.21.0"
author: QuyIT Platform
created_date: "2026-08-10"
updated_date: "2026-12-29"
argument-hint: "[--sub-claude|--hierarchical-claude|--no-hierarchical-claude] [--claude-depth=N] [--claude-dirs=a,b] [--rtk|--no-rtk] [--opencode]"
metadata:
  author: QuyIT Platform
  version: "1.21.0"
  created_date: "2026-08-10"
  updated_date: "2026-12-29"
---

# nqdev-init-agents

## Goal

Analyze the project, then create the set of AI agent guidance files, never overwriting existing files.

## Flags

| Flag                                     | Effect                                                       |
| ---------------------------------------- | ------------------------------------------------------------ |
| `--sub-claude` / `--hierarchical-claude` | Create layered CLAUDE.md files (see "Hierarchy")             |
| `--no-hierarchical-claude`               | Disable hierarchical mode                                    |
| `--claude-depth=N`                       | Depth 1-15, default 2                                        |
| `--claude-dirs=a,b`                      | Target folders, default auto-detected (src, tests, db, docs) |
| `--rtk` / `--no-rtk`                     | Enable/disable `.rtk/`, default auto-detected                |
| `--opencode`                             | Create OpenCode config and `.env` (see "Options")            |

## Tasks

Order is up to you, except items marked MANDATORY.

1. Inspect the project folder, detect existing CLAUDE.md files (keep them, never overwrite). Detect structure and tech stack.
2. Create the root `CLAUDE.md`: code, test and deploy conventions, plus the callouts "Database Safety", "Git Safety", "Workflow Safety" pointing to code-rules.md.
3. Create `.claudeignore` (build artifacts, secrets, vendor).
4. **MANDATORY, independent of flags:** create `.claude/rules/code-rules.md` by copying `templates/code-rules.md` of this skill (path relative to the skill's root folder (the _Base directory for this skill_ line Claude Code shows when loading the skill)), including the Testing section (default test phone numbers `0909090909`, `0765418062`; no other numbers) and the policies in "Nội dung code-rules.md" below, copied verbatim: Testing, Comment (with dev label), Database Execution Policy, Git Commit Policy, Development Workflow Policy, Task Execution Policy. Create `.claude/.gitignore` with `.env`, `*.share.json`, `dev.local.json`, `dev.local.jsonc`, `assign-tasks/`, `prompts/`; if the file already exists, only append the missing lines.
5. Add optional parts per flags (hierarchical, `.rtk/`, `.opencode/`, settings).
6. Create the `draft/` scratch folder (see "Draft folder") and the `plans/` folder (see "Plans folder"), independent of flags.
7. Add `.vscode/` to the root `.gitignore` unless a `.vscode` or `.vscode/` line is already there (create the file if absent), independent of flags. Leave other lines untouched.
8. Summarize: files created, files skipped because they exist (including `draft/` and `plans/`).

## Hard constraints

- Never overwrite existing files. `.env` must not be committed; no `!.env` line in `.gitignore`.
- The dev's comment label comes from `.claude/dev.local.json` or `.claude/dev.local.jsonc`; if absent, suggest one from `git config`, confirm once, then save it to `.claude/dev.local.jsonc` (not committed).
- The four policies (DB, Git, Workflow, Task Execution) must match the verbatim text below exactly; never shorten or paraphrase. Generated files keep the Vietnamese text of the templates and verbatim blocks.

## Done when

CLAUDE.md and code-rules.md exist, `draft/`, `draft/docs/` and `plans/` have `.gitkeep`, `.gitignore` is correct (including the `draft/*` block and the `.vscode/` line; with `--rtk`, `.rtk/.rtk-usage.md` is not ignored and other files in `.rtk/` are), and the final report lists files created and skipped.

## Nội dung code-rules.md (nguyên văn)

## Comment Rule

1. Chỉ comment khi logic phức tạp, workaround tạm, hoặc edge case đặc biệt.
2. Comment giải thích WHY, không giải thích WHAT.
3. Sửa code → sửa/xóa comment cũ theo, không để lỗi thời.
4. Code tự rõ nghĩa (CRUD đơn giản, tên biến/hàm rõ ràng) → không comment.
5. Comment ngắn: mặc định một dòng (tối đa khoảng 100 ký tự); không viết nhiều đoạn, không kể lịch sử thay đổi (đã có git).

### Comment label (per developer)

1. Read `.claude/dev.local.json` → `label`, else `.claude/dev.local.jsonc`; if present, use it without asking.
2. Otherwise suggest a label from `git config user.name` / `user.email`, ask the dev to confirm or override once, then save it to `.claude/dev.local.jsonc` when neither file exists (not committed).
3. Format: `<comment-syntax> [<label>] <WHY explanation>`, e.g. `// [<label>] ...`, `# [<label>] ...`, `-- [<label>] ...`.

---

## Database Execution Policy

NOT run by Claude — cần DBA review

1. Claude/agents never execute SQL directly against any database (dev, staging, production), by any means (CLI, ORM migration tool, MCP DB connector).
2. Applies to all DDL (`CREATE`/`ALTER`/`DROP`/`TRUNCATE`), DML (`INSERT`/`UPDATE`/`DELETE`) and schema migrations.
3. Write the statement into the chat session only, prefix it with `-- NOT run by Claude — cần DBA review`, then stop. A human DBA reviews and executes it.
4. Read-only `SELECT` for diagnostics/inspection is the only exemption.

---

## Git Commit Policy

1. KHÔNG tự ý `git commit` (kể cả `--amend`) — luôn hỏi và chờ dev xác nhận rõ ràng trước khi commit.
2. Khi hỏi, nêu rõ: danh sách file sẽ commit + message dự kiến.
3. Xác nhận cho 1 lần commit không áp dụng cho các lần sau — mỗi lần commit hỏi lại.
4. Không tự `git push`, `git push --force`, `git reset --hard`, tạo/xóa branch, tag nếu dev chưa yêu cầu.

---

## Development Workflow Policy

0. Yêu cầu tính năng mới, sửa bug hoặc chuẩn bị release: nếu plugin `nqdev` đã cài, đề xuất chạy `/nqdev:nqdev-task-flow <feature|bugfix|release>` trước khi phân tích hay code; người dùng từ chối thì làm theo các mục dưới.
1. Trong session trao đổi: chỉ phân tích yêu cầu mới và hỏi làm rõ — KHÔNG viết/sửa code.
2. Sau khi phân tích xong: viết plan (phạm vi, file sẽ đổi, các bước) rồi dừng lại chờ duyệt. Ưu tiên dùng skill `/nqdev:nqdev-write-plan` để viết plan (nếu có), lưu vào `plans/` ở root repo; không có thì tự viết theo cấu trúc trên.
3. Chỉ bắt đầu code sau khi dev duyệt plan rõ ràng. Im lặng hoặc trả lời mơ hồ = chưa duyệt.
4. Tuyệt đối không viết code khi đang trao đổi mà chưa có sự cho phép.
5. Plan thay đổi đáng kể trong lúc làm → dừng lại, cập nhật plan, xin duyệt lại.
6. Viết code xong (từng bước hoặc toàn bộ) → cập nhật trạng thái vào plan (bước nào xong / đang làm / còn lại) rồi báo dev.

## Task Execution Policy

1. Mỗi lần chỉ làm một task trong plan đã duyệt; không tự mở rộng phạm vi.
2. Làm trên nhánh riêng; mỗi task một commit nhỏ, đúng phạm vi. Tạo nhánh và commit theo Git Commit Policy (hỏi và chờ dev xác nhận).
3. Trước khi code: nêu file sẽ sửa. Cần sửa file ngoài danh sách đó hoặc thêm thư viện mới → dừng và hỏi; chưa được duyệt thì không làm.
4. Sau mỗi task: báo những gì đã đổi và task tiếp theo trong plan (cập nhật trạng thái plan theo mục 6 của Development Workflow Policy).
5. Gặp mơ hồ hoặc xung đột với plan: dừng và hỏi, không tự quyết.

## Draft folder

`draft/` holds only **unfinalized** documents (draft specs, notes, proposals, docs awaiting review), never committed. Never put tmp files or session scripts in `draft/` (see "Session scripts"). Structure:

```
draft/
├── .gitkeep
└── docs/
    └── .gitkeep      # nháp tài liệu
```

- Create `draft/.gitkeep` and `draft/docs/.gitkeep` (empty files). Skip any that exist, never overwrite.
- Add the block below to the project's root `.gitignore` if there is no `draft/*` line yet. If an old `draft/*` block exists (missing lines), replace the whole block with the one below instead of inserting single lines: line order decides the result, and appending lines at the end would re-ignore `draft/docs/.gitkeep`:
  ```
  # draft/ là thư mục tạm để lưu các file draft, không commit các file trong đó trừ .gitkeep
  draft/*
  !draft/.gitkeep
  !draft/docs/
  draft/docs/*
  !draft/docs/.gitkeep
  ```
  Without a `.gitignore`, create one with only this block. `!draft/docs/` and `draft/docs/*` are needed: `draft/*` also ignores the `draft/docs/` folder, and Git does not descend into ignored folders, so `!draft/docs/.gitkeep` alone has no effect.
  Verify with **untracked** probe files: `touch draft/probe.txt draft/docs/probe.txt && git check-ignore -v draft/probe.txt draft/docs/probe.txt`, both must be ignored; then delete the probes. Never verify with `git check-ignore` on `.gitkeep`: tracked files always report "not ignored", giving a misleading result.
- Write into the root `CLAUDE.md` (in the project's documentation language, default Vietnamese): `draft/` holds unfinalized documents (not committed), `draft/docs/` holds document drafts; session scripts go in `.rtk/script/`, never in `draft/`.
- Always created by default, no flag to toggle.

## Plans folder

`plans/` holds execution plans and work logs, **committed** with the code (no `.gitignore` entry).

- Create an empty `plans/.gitkeep`. Skip it if it exists, never overwrite.
- Write into the root `CLAUDE.md` (in the project's documentation language, default Vietnamese), next to the `draft/` line: `plans/` holds execution plans and work logs (committed); plan files are written with the skill `/nqdev:nqdev-write-plan` (`plans/STT-YYYY-MM-DD-slug.md`).
- Always created by default, no flag to toggle.

## Session scripts

Every script generated for a work session (draft, tmp or throwaway scripts) goes in `.rtk/script/`, the only allowed place; never in `draft/` or elsewhere. The folder is created on demand (`mkdir -p`), has no `.gitkeep`, is not committed (ignored in `.rtk/.gitignore`). This rule is always written into the root `CLAUDE.md` (next to the `draft/` line), regardless of `--rtk`.

## Hierarchy (`--sub-claude`)

Also create `src/CLAUDE.md`, `tests/CLAUDE.md`, `db/CLAUDE.md`, `docs/CLAUDE.md` (or per `--claude-dirs`). When accessing a file, use the nearest CLAUDE.md, merged with parent and root CLAUDE.md files (most specific wins).

## Options

- **`--rtk`:** create `.rtk/`, `.rtk/.gitignore` (`*.tmp`, `*.cache`, `*.log`, `.env.local`, `node_modules/`, `*.rtk`, `script/`, `!.rtk-usage.md`; if the file exists, only append the missing lines), `.rtk/.rtk-usage.md` (skip if present, never overwrite; never create `.rtk-usage.md` at the project root), and add an .rtk section to the root CLAUDE.md that links to `[.rtk/.rtk-usage.md](.rtk/.rtk-usage.md)`.
  Also create an empty `.rtk/.gitkeep` (skip if present) and add this block to the project's root `.gitignore` if missing (create the file if there is none), leaving other lines untouched:
  ```
  .rtk/*
  !.rtk/.gitkeep
  !.rtk/.gitignore
  ```
  Replace any existing `.rtk` or `.rtk/` line with the block instead of appending below it: Git does not look inside an ignored directory, so the `!` lines would have no effect. `.rtk/*` ignores only the files inside `.rtk/`, so Git still reads `.rtk/.gitignore`, whose `!.rtk-usage.md` line keeps the usage file tracked.
  Old layout: if the root `.gitignore` has a `.rtk-usage.md` line, tell the dev and leave it. If `.rtk-usage.md` exists at the root and `.rtk/.rtk-usage.md` does not, report it in the summary and suggest `git mv .rtk-usage.md .rtk/.rtk-usage.md`; never move or delete it yourself.
  Verify: `git check-ignore -v --no-index .rtk/.rtk-usage.md` must match the `!.rtk-usage.md` line of `.rtk/.gitignore` (not ignored), and an untracked probe file in `.rtk/` (e.g. `.rtk/probe.txt`) must be ignored; delete the probe afterwards.
- **`--opencode`:** create `.opencode/opencode.jsonc` (`$schema` https://opencode.ai/config.json; fill `mcp` from `.mcp.json` if present), `.opencode/.gitignore` (`.env.local`, `*.env`, `build/`, `dist/`), a sample `.env` at the root; edit the root `.gitignore` (remove `!.env`, add `.env`, `.env.local`, `.env.*.local`); note it in CLAUDE.md.
- **Settings (when the dev asks):** `.claude/settings.share.json` per machine, not committed; generate only `{"permissions": {"allow": []}}` or values the dev provides, never invent patterns.
- **`.claude/dev.local.jsonc` (new files; an existing `.claude/dev.local.json` is still read):** `{"label": "...", "name": "...", "jira": {"project": "", "epic": ""}, "git": {"username": "", "base_url": "", "default_branch": "main", "feature_branch_prefix": ""}, "opencode": {"agent": "build", "model": "opencode-go/beam-contributor", "models": []}}` per dev, not committed. `git`: `username` is the username on the git host, `base_url` the URL of the root git group, `default_branch` the branch MRs merge into (change it if the repo uses e.g. `develop`), `feature_branch_prefix` the prefix of the dev's branch names (e.g. `<username>/`). Never put tokens in this file.

Reply to the user in their language (default Vietnamese); keep technical terms in English.
