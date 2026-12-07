---
description: "Usage: /nqdev:nqdev-cmd-plans-cleanup [file1 file2 ... | regex] — Scans all of plans/ or only the given files (several file names or 1 regex), finds duplicate content (within 1 file and across files) and frontmatter that contradicts the content, asks to confirm each change before editing, then writes a summary report"
argument-hint: "[file1.md file2.md ... | \"regex\"] (bỏ trống = quét toàn bộ plans/)"
---

# Clean up and fix Plans — $ARGUMENTS

The argument is **optional** and limits which files in `plans/` are processed:

- **Empty** ($ARGUMENTS empty): scan and process all `plans/*.md` (default).
- **List of file names/paths** (2+ tokens, separated by spaces or commas, e.g. `001-2026-09-01-foo.md, 002-2026-09-05-bar.md`): process exactly these files.
- **A single token**: if it exactly matches a real file in `plans/`, treat it as a file name; otherwise treat it as a **regex** matched against the file names (basename, no path) of every file in `plans/`.

## Step 0 — Resolve scope and check `plans/`

1. If `plans/` does not exist, or has no `.md` file (not counting `cleanup-report-*.md`): show this message and **stop immediately**, doing nothing else.

```
📁 Không tìm thấy file plan nào trong plans/.

Chưa có gì để dọn dẹp. Tạo plan bằng `/nqdev:nqdev-task-flow feature` (bước plan), hoặc skill `nqdev-write-plan`.
```

2. Resolve the **target file set** from $ARGUMENTS per the rules above (file list / regex / everything if empty). Always exclude `cleanup-report-*.md`.
3. If an argument was given but the target set is **empty** (no listed name matches, or the regex matches nothing): show this message and **stop immediately**; never fall back to scanning everything.

```
⚠️ Không tìm thấy file nào khớp với "<tham số đã truyền>" trong plans/.

Các file hiện có trong plans/: <liệt kê tên file, hoặc "(không có)">
```

4. Print the list of target files for this run before Step 1, so the user knows the scope.

## Step 1 — Collect data

- For the **target set** (resolved in Step 0): read the full frontmatter (`type`, `complexity`, `status`/`impact`, `related_issues`, `related_prs`, ...) and all content by section. Identify each file's template by its sections:
  - **`nqdev-task-flow` plan** (template in `${CLAUDE_PLUGIN_ROOT}/skills/nqdev-task-flow/references/feature.md`): Mục tiêu, Phạm vi, File dự kiến thay đổi, Các bước, Kiểm thử, Rủi ro và câu hỏi mở; frontmatter `status` is `todo` / `approved` / done
  - **Pre-Execution Planning** (`nqdev-write-plan` template): sections 1–6 (Bối cảnh, Approach và quyết định đã chốt, Tiến độ, Risks và Unknowns, Tiêu chí hoàn thành, Câu hỏi / Phụ thuộc); older plans may use old names (Phân tích/Bối cảnh, Approach/Strategy, Todo, Risks & Unknowns, Success Criteria, Questions/Dependencies)
  - **Post-Execution Logging** (`nqdev-write-plan` template): sections 1–7 (Bối cảnh, Công việc đã thực hiện, Files đã thay đổi, Trạng thái hiện tại, Việc còn mở, Bài học rút ra, Tham khảo bên ngoài)
- If the target is only part of `plans/` (filtered by argument): also read the "Bối cảnh"/"Công việc đã thực hiện" sections of the **other** files in `plans/`, only as comparison data for Step 3; these files are never edited.
- A file matching no template (missing frontmatter or very different sections): still read its raw content, but note "không theo template chuẩn" when reporting findings in it; never force a structural fix unless the user confirms separately.

## Step 2 — Find duplicates within a file

- **Target files** only. In each file, compare the content of sections (not headings, the actual content) for repeated passages, e.g. the same risk described in both "Bối cảnh" and "Risks & Unknowns", or the same work step listed twice in "Công việc đã thực hiện".
- Count as duplicate only when the content **means the same** (paraphrases count), not short phrases matching by chance.

## Step 3 — Find duplicates across files

- Compare the "Bối cảnh"/"Phân tích"/"Công việc đã thực hiện" content of **each target file** with other files across `plans/` (including non-target files, using the comparison data from Step 1) to find 2+ files recording the same decision/work.
- Compare files with similar slugs or an obvious shared topic first; consider the whole set only when there are few files (avoid O(n²) comparisons when `plans/` is large).
- Duplicate between a target file and a **non-target** file: propose edits only on the target side (remove/merge the duplicate), never touch the non-target file even if it holds the same content.
- Both files in the target: propose as a normal cross-file duplicate (may ask to edit one or both files, depending on the proposal).

## Step 4 — Find errors: frontmatter contradicting content

**Target files** only. For each file, check these contradictions between frontmatter and actual content:

- `status: completed` (or the line `**Trạng thái:** ✅ Đã hoàn thành`) while "Việc còn mở"/Todo still has at least one unticked `- [ ]`.
- `status: in_progress`/`blocked` while "Trạng thái hiện tại" clearly says everything is done.
- The body's `> **Trạng thái:**` line differs from the frontmatter `status` (e.g. frontmatter `blocked` but body "🚧 Đang thực hiện").
- `type`/`complexity`/`impact` clearly mismatch the file's description (e.g. `type: bug-fix` while the content is entirely a new feature).

Never infer contradictions beyond these 4 kinds; if suspicious but unsure, do not list it as a finding.

## Step 5 — Present each finding and ask for confirmation

For **each** finding (internal duplicate, cross-file duplicate, or frontmatter contradiction), print in this format (Vietnamese):

```
🔎 Phát hiện #<n> — <loại: Trùng lặp nội bộ | Trùng lặp chéo | Frontmatter mâu thuẫn>
File: <đường dẫn plan, hoặc 2 đường dẫn nếu là trùng lặp chéo>
Vị trí: <mục/dòng cụ thể>
Vấn đề: <mô tả ngắn gọn>
Đề xuất sửa: <nội dung sẽ thay đổi, diễn đạt rõ trước/sau>

Áp dụng thay đổi này? (Y/N)
```

- Ask about **one finding at a time**, never several in one question.
- Overwrite a file only on an explicit **Y** for that finding. Any other answer (N, skip, unclear) → leave the file unchanged, record it as "bỏ qua".
- When editing: only remove/merge the identified duplicate, or fix exactly the frontmatter value/section pointed out; never rewrite the whole file, never add content beyond the proposal, keep the file's existing section structure.
- Never edit any file outside `plans/`, and within `plans/` **never edit files outside the target set** resolved in Step 0, even when such a file appears in a cross-file finding (see Step 3).

## Step 6 — Write the summary report

After asking about every finding, create `plans/cleanup-report-YYYY-MM-DD.md` (YYYY-MM-DD = run date) with this content (Vietnamese):

```markdown
# Plans Cleanup Report — YYYY-MM-DD

## Phạm vi quét
- Tham số truyền vào: `<$ARGUMENTS hoặc "(không có — quét toàn bộ)">`
- File đã xử lý: <liệt kê tên file trong tập target>

## Đã áp dụng
| # | Loại | File | Thay đổi |
|---|---|---|---|
| 1 | Trùng lặp nội bộ / Trùng lặp chéo / Frontmatter mâu thuẫn | `<file>` | <mô tả ngắn> |

## Đã bỏ qua (không xác nhận)
| # | Loại | File | Lý do đề xuất |
|---|---|---|---|
| 1 | ... | `<file>` | <mô tả ngắn> |

## Tổng kết
- Tổng số phát hiện: <n>
- Đã áp dụng: <n>
- Bỏ qua: <n>
```

If Steps 2–4 found nothing (plans/ is clean), still create the report with "Không phát hiện trùng lặp hoặc sai sót nào trong lần quét này."; never skip the report.

Write all user-facing output in Vietnamese; keep technical terms in English.
