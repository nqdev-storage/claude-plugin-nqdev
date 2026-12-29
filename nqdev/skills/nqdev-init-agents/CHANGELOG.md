# CHANGELOG — nqdev-init-agents

Format: `## [version] — date`. Versions follow Semantic Versioning (MAJOR.MINOR.PATCH).

---

## [1.21.0] — 2026-12-29

### Changed
- Khối `git` trong mẫu `.claude/dev.local.jsonc`: `default_branch` (mặc định `main`) thay `base_dev_branch`, thêm `feature_branch_prefix`. `username`, `base_url`, `feature_branch_prefix` để trống cho từng dev tự điền. File đã tồn tại không bị sửa; `nqdev-merge-request-writer` 1.3.0 vẫn đọc `base_dev_branch` của file cũ.

## [1.20.0] — 2026-12-29

### Added
- Mẫu `.claude/dev.local.jsonc` có thêm khối `git` (`username`, `base_url`, `base_dev_branch`, mặc định `develop`). `nqdev-merge-request-writer` 1.2.0 dùng `base_dev_branch` làm base mặc định. File đã tồn tại không bị sửa.

## [1.19.0] — 2026-12-28

### Added
- Tạo thư mục `plans/` (có `plans/.gitkeep`, được commit) không phụ thuộc flag; đã có thì bỏ qua. `CLAUDE.md` gốc ghi `plans/` chứa plan và work log, tạo theo `/nqdev:nqdev-write-plan`.

### Changed
- `code-rules.md` 2.2.3: Development Workflow Policy mục 2 đổi `/nqdev-write-plan` thành `/nqdev:nqdev-write-plan` và nêu plan lưu ở `plans/`.

## [1.18.1] — 2026-12-24

### Added
- Frontmatter có `argument-hint` liệt kê các flag, hiện trong gợi ý autocomplete của Claude Code khi gõ `/nqdev:nqdev-init-agents`.

## [1.18.0] — 2026-12-24

### Added
- Mẫu `.claude/dev.local.jsonc` có thêm khối `jira` (`project`, `epic`) để mỗi dev ghi project và epic Jira mặc định.

## [1.17.0] — 2026-12-24

### Changed
- `.claude/.gitignore` do skill tạo có thêm `prompts/` (prompt đã refine lưu ở `.claude/prompts/`, không commit). File đã tồn tại thì chỉ nối thêm dòng còn thiếu.
- Định dạng lại `SKILL.md` (căn bảng, dòng trống sau tiêu đề), không đổi nội dung khác.

## [1.16.2] — 2026-12-23

### Changed
- Rút gọn `description` (880 → 578 ký tự): giữ câu kích hoạt ở đầu và danh sách flag, bỏ phần mô tả chi tiết file đã có trong body.

## [1.16.1] — 2026-12-23

### Changed
- `description` liệt kê các flag (`--sub-claude`/`--hierarchical-claude`, `--no-hierarchical-claude`, `--claude-depth=N`, `--claude-dirs=a,b`, `--rtk`/`--no-rtk`, `--opencode`) kèm tác dụng, thêm cụm kích hoạt "khởi tạo rule/agent cho dự án"; câu kích hoạt (`Use when ...`) chuyển lên đầu để không mất khi description bị cắt.

## [1.16.0] — 2026-12-21

### Changed
- `.rtk-usage.md` chuyển vào `.rtk/`: `--rtk` tạo `.rtk/.rtk-usage.md` (bỏ qua nếu đã có), không tạo ở gốc. `.rtk/.gitignore` có thêm `!.rtk-usage.md` để file không bị khối `.rtk/*` của `.gitignore` gốc bỏ qua. Mục .rtk trong `CLAUDE.md` gốc link tới `.rtk/.rtk-usage.md`.
- Project kiểu cũ (`.rtk-usage.md` ở gốc): chỉ báo trong phần tổng kết và đề xuất `git mv`, không tự di chuyển; dòng `.rtk-usage.md` trong `.gitignore` gốc được báo, không tự xoá.
- Kiểm cuối bằng `git check-ignore -v --no-index .rtk/.rtk-usage.md` và một file thử chưa track trong `.rtk/`.

## [1.15.0] — 2026-12-19

### Added
- Bước 7: luôn thêm `.vscode/` vào `.gitignore` gốc nếu chưa có dòng `.vscode` hoặc `.vscode/` (không phụ thuộc flag, giữ nguyên các dòng khác). Bước tóm tắt đổi thành bước 8; tiêu chí hoàn thành nhắc dòng `.vscode/`.

## [1.14.0] — 2026-12-19

### Changed
- Label comment của dev đọc từ `.claude/dev.local.json`, không có thì `.claude/dev.local.jsonc`; chưa có file nào thì tạo `.claude/dev.local.jsonc` để lưu label. `.claude/.gitignore` có thêm `dev.local.jsonc`. Khối Comment label ở `SKILL.md` và `templates/code-rules.md` cập nhật giống nhau.

## [1.13.0] — 2026-12-08

### Changed
- `.claude/.gitignore` có thêm `assign-tasks/` (file giao việc của `nqdev-write-plan`, không commit). File đã tồn tại thì chỉ nối thêm dòng còn thiếu.

## [1.12.0] — 2026-12-08

### Changed
- `--rtk`: tạo thêm `.rtk/.gitkeep` và ghi khối `.rtk/*`, `!.rtk/.gitkeep`, `!.rtk/.gitignore` vào `.gitignore` gốc của dự án; dòng `.rtk` hoặc `.rtk/` cũ được thay bằng khối này.

## [1.11.0] — 2026-12-08

### Removed
- Không còn tạo `docs/Business-Document.md`; xoá `templates/Business-Document.md` và các tham chiếu. File đã có ở repo đích không bị đụng tới.

## [1.10.0] — 2026-12-07

### Changed
- SKILL.md viết lại bằng tiếng Anh để tiết kiệm token; khối policy code-rules.md nguyên văn và `templates/` giữ nguyên; `manifest.json` cập nhật version.

## [1.9.0] — 2026-12-05

### Added
- Section "Script của phiên": session scripts (draft, tmp, throwaway) live only in `.rtk/script/`, created on demand and ignored via `script/` in `.rtk/.gitignore`. The rule is always written to the root `CLAUDE.md`, independent of `--rtk`.

### Changed
- Section "Thư mục draft": `draft/` holds only unfinalized documents (draft specs, notes, proposals, docs awaiting review); it is not for tmp files or scripts.
- Description and the root `CLAUDE.md` line updated to match.

## [1.8.2] — 2026-11-26

### Fixed
- Section "Thư mục draft": the `draft/*` ignore block also ignored the `draft/docs/` directory, so `!draft/docs/.gitkeep` never applied and `draft/docs/.gitkeep` was not committed. The block now re-includes the directory (`!draft/docs/`) and ignores its contents (`draft/docs/*`) before allowing `.gitkeep`.
- Added a verification step using an untracked probe file (`git check-ignore` on a tracked `.gitkeep` always reports "not ignored" and cannot detect this bug).
- When the target `.gitignore` already has a `draft/*` block, the skill replaces the whole block instead of appending missing lines (appending `!draft/docs/` and `draft/docs/*` after `!draft/docs/.gitkeep` would ignore `.gitkeep` again).

## [1.8.1] — 2026-11-21

### Changed
- `templates/Business-Document.md`: states it is project-level only and points to `docs/brd/` for module requirements; "Success Criteria" lists project outcomes and points to BRD sections 1 and 7 for MVP scope instead of a feature list; "Related Documents" drops the `SPECS.md` link (not created in target repos) and links `docs/brd/`.
- `templates/agents.md`: documentation agents read `docs/Business-Document.md` only when it has been filled in.
- SKILL.md step 5 and README: Business-Document does not replace per-module BRDs (`nqdev-brd-prd-writer`).
- Existing `docs/Business-Document.md` files in target repos are not overwritten; update them by hand if needed.

## [1.8.0] — 2026-11-20

### Added
- Step 6 and section "Thư mục draft": always create `draft/.gitkeep` and `draft/docs/.gitkeep` (no overwrite), append the `draft/*` ignore block (`!draft/.gitkeep`, `!draft/docs/.gitkeep`) to the target `.gitignore` if missing, and note `draft/` in the root `CLAUDE.md`.

### Changed
- Completion criteria and final summary now include `draft/`.

## [1.7.1] — 2026-11-19

### Changed
- Comment label examples (SKILL.md and `templates/code-rules.md` v2.2.2) use the `[<label>]` placeholder instead of a fixed `[nqdev]` label.

## [1.7.0] — 2026-11-19

### Changed
- Development Workflow Policy rule 0 (SKILL.md and `templates/code-rules.md` v2.2.1) suggests `/nqdev:nqdev-task-flow` (skill `nqdev-flow` was renamed). Existing `code-rules.md` files are not overwritten; edit rule 0 by hand.
- Description points to `nqdev-task-flow` instead of `nqdev-flow`.

## [1.6.4] — 2026-11-17

### Fixed
- Step 4 resolves the template path from the skill's base directory instead of `${CLAUDE_PLUGIN_ROOT}`, which may not be substituted.

## [1.6.3] — 2026-11-17

### Added
- Development Workflow Policy rule 0 (`templates/code-rules.md` v2.2.0): for new features, bug fixes and releases, suggest `/nqdev:nqdev-flow` first when the `nqdev` plugin is installed. Existing `code-rules.md` files are not overwritten.

### Changed
- Description: not for a plain codebase-summary CLAUDE.md (built-in `/init`) or while building a feature.
- Steps 4-5 point to `templates/code-rules.md` and `templates/Business-Document.md`, so generated files match the bundled templates.
- `compatibility`: Claude.ai prints the files to chat instead of writing them.

## [1.6.2] — 2026-11-16

### Changed
- `docs/PRD.md`, `docs/SPECS.md`, `manifest.json`: removed the non-existent `nqdev-codebase-analyst` from related skills; renamed `nqdev-client-requirement-insight` to `nqdev-requirement-estimator`. Documentation only.

## [1.6.1] — 2026-11-11

### Added
- Comment Rule rule 5: comments are short by default (one line, about 100 characters); no multi-paragraph comments, no change-history narration (`templates/code-rules.md` v2.1.1).

## [1.6.0] — 2026-11-09

### Added
- Task Execution Policy in generated `code-rules.md` (`templates/code-rules.md` v2.1.0): one task at a time within the approved plan, small scoped commits, declare files before coding, no new dependencies or out-of-scope edits without approval, stop and ask on ambiguity.

### Changed
- The hard constraint in SKILL.md covers four verbatim policies (DB, Git, Workflow, Task Execution).
- README and manifest list the full `code-rules.md` contents.

## [1.5.0] — 2026-11-04

### Changed
- SKILL.md refactored from about 1155 to about 47 lines (progressive disclosure); history moved to this file, optional setups to `references/`.
- `code-rules.md` is a mandatory step (it was nested under "Optional").
- `templates/code-rules.md` v2.0.0 adds Comment Rule (4 rules plus per-dev label) and the Database, Git and Workflow policies.
- `settings.share.json` is documented as per-machine and not committed; unverified `claude.ai/*` permission patterns removed.
- Frontmatter aligned with the project metadata template.

## [1.4.13] — 2026-09-28

### Changed
- Comment Rule cut from about 250 lines to 4 rules: dropped the philosophy essay, decision matrix, per-language examples and checklist; same intent (WHY not WHAT, only non-obvious logic, clean up on update).

## [1.4.12] — 2026-09-27

### Added
- Database Execution Policy in `code-rules.md`: Claude/agents never execute SQL against any database (dev, staging, production) by any means (CLI, ORM, MCP). Applies to DDL, DML and migrations; read-only `SELECT` is exempt. SQL is tagged `-- NOT run by Claude — cần DBA review` for a DBA to run.
- "Database Safety" callout in the root CLAUDE.md.

## [1.4.11] — 2026-09-27

### Added
- `--opencode` flag: creates `.opencode/opencode.jsonc` (schema reference, MCP section filled from `.mcp.json` if present), `.opencode/.gitignore` and a `.env` template.
- Fixes the project `.gitignore`: removes `!.env` lines and ignores `.env`.

## [1.4.10] — 2026-09-25

### Changed
- Renamed `.claude/settings.local.json` to `.claude/settings.share.json`; `.gitignore` pattern changed from `*.local.json` to `*.share.json`.

## [1.4.9] — 2026-09-24

### Added
- Optional `.claude/settings.local.json` generation with a `permissions.allow` array (renamed in 1.4.10).

## [1.4.8] — 2026-09-21

### Changed
- Merged `testing-rules.md` and `comment-cleanup-rule.md` into a single `code-rules.md`: testing rules with the approved phone numbers (`0909090909`, `0765418062`) plus comment guidelines.

## [1.4.7] — 2026-08-28

### Added
- `--rtk` and `--no-rtk` flags; `.rtk/` setup is auto-detected from the project type by default.

### Removed
- `.rtk-gitkeep` references.

## [1.4.6] — 2026-08-25

### Changed
- `.rtk/.gitignore` template gains RTK AI references and a note on what does and does not belong in `.rtk/`.

## [1.4.5] — 2026-08-20

### Added
- `.rtk/` directory for runtime and temporary files (git-ignored), `.rtk/.gitignore` template and `.rtk-usage.md`.

## [1.4.4] — 2026-08-20

### Added
- `.claude/rules/` directory with `testing-rules.md` (replaced by `code-rules.md` in 1.4.8).

### Changed
- `agents.md` reduced to a pure routing guide that points to `.claude/rules/`.

## [1.4.3] — 2026-08-13

### Added
- `agents.md` template: routing guide for AI agents, with the core phone-number testing rule.

## [1.4.2] — 2026-08-13

### Added
- `docs/Business-Document.md` template (vision, goals, stakeholders, KPIs, risks).

## [1.4.1] — 2026-08-13

### Added
- `.claude/.gitignore` created with `.claude/` (`.env`, `*.local.json`, secrets and temp patterns).

## [1.4.0] — 2026-08-10

### Added
- Optional hierarchical CLAUDE.md (`src/`, `tests/`, `db/`, `docs/`) with scope resolution; off by default.
- Flags `--hierarchical-claude`, `--sub-claude`, `--claude-depth=N`, `--claude-dirs=a,b`.
- `docs/SPECS.md`, `docs/PRD.md`, `docs/INDEX.md`.

## [1.3.0] — 2026-07-28

### Added
- Root CLAUDE.md, tech stack detection (Node.js, Next.js, Python, Java/Spring, PHP/Laravel, .NET, Go/Ruby), `.claudeignore`, optional `.claude/` configuration, 6 templates, basic CLI.

## [1.2.0] — 2026-07-15

### Changed
- Improved `.claudeignore` patterns and artifact detection; fixed false positives.

## [1.1.0] — 2026-07-01

### Changed
- Larger template library, better error messages and project analysis, more frameworks; fixed stack-detection edge cases.

## [1.0.0] — 2026-06-15

### Added
- Initial release: root CLAUDE.md generation, basic tech stack detection, template system, CLI.
