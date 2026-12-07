---
description: Syncs and filters issues from a per-sprint Google Sheet tracker; each sprint has its own sheet link, and the sprint→link mapping is saved for reuse. Needs the claude.ai Google Drive connector
argument-hint: "menu | add --sprint \"<name>\" --url \"<sheet_url>\" | sprints | sync [--sprint \"<name>\" | --url \"<sheet_url>\"] --dev \"<name>[,<name>...]\" [--save <path>]"
allowed-tools: mcp__claude_ai_Google_Drive__read_file_content, mcp__claude_ai_Google_Drive__get_file_metadata, Read, Write, Edit, Bash(mkdir:*), Bash(echo:*), Bash(cygpath:*)
---

# Tracker Google Sheet Sync (per sprint) — $ARGUMENTS

## Step 0 — If $ARGUMENTS is empty or `menu`

Show the menu block below (verbatim, Vietnamese) IMMEDIATELY, then STOP — call no tools.

```
📊 /nqdev:tracker-gs-sync — Đồng bộ issue từ Google Sheet, mỗi sprint 1 link riêng

  menu                                                  Hiện menu này
  add --sprint "<name>" --url "<sheet_url>"             Lưu link sheet cho 1 sprint
  sprints                                                Liệt kê các sprint đã lưu
  sync --sprint "<name>" --dev "<name>[,<name>...]"     Sync theo sprint đã lưu
       [--save <path>]
  sync --url "<sheet_url>" --dev "<name>[,<name>...]"   Sync trực tiếp bằng link (không lưu)
       [--save <path>]

Ví dụ:
  /nqdev:tracker-gs-sync add --sprint "Sprint 17/7-31/7" --url "https://docs.google.com/spreadsheets/d/<fileId>/edit?gid=123#gid=123"
  /nqdev:tracker-gs-sync sprints
  /nqdev:tracker-gs-sync sync --sprint "Sprint 17/7-31/7" --dev "Quý"
  /nqdev:tracker-gs-sync sync --url "https://docs.google.com/spreadsheets/d/<fileId>" --dev "Quý,Phúc" --save "sprint-issues.md"

Ghi chú quan trọng:
  - Cần bật connector Google Drive trong claude.ai (Settings → Connectors). Chưa bật thì lệnh không đọc được sheet.
  - Sheet phải được share (tối thiểu Viewer) cho tài khoản Google đang kết nối với Drive integration —
    nếu không sẽ gặp lỗi 401/"Requested entity was not found".
  - Mapping sprint→link được lưu tại: $HOME/.claude/tracker-gs-sprints.json (dùng chung mọi project,
    không theo repo cụ thể).
```


## Registry file

Fixed path: `$HOME/.claude/tracker-gs-sprints.json` (Windows: usually `C:\Users\<user>\.claude\tracker-gs-sprints.json`). Read/Write need an absolute path: get the home folder with `echo $HOME`, never guess. On Windows (Git Bash) it looks like `/c/Users/...`: convert to `C:\Users\...` with `cygpath -w "$HOME"` before passing to Read/Write.

Structure:
```json
{
  "<sprint name>": {
    "url": "<full sheet url as given by user>",
    "fileId": "<extracted file id>",
    "addedAt": "<ISO date, current date from context>"
  }
}
```

If the file does not exist: treat the registry as empty `{}` when reading; on first write, create it (no `mkdir` needed, `.claude` already exists in the home folder).

The registry is global (shared by every project), so sprint names should tell projects apart when the user works on several in parallel (e.g. `"<dự-án> Sprint 17/7-31/7"` rather than just `"Sprint 17/7-31/7"`). If the user does not and a sprint name collides across projects, ask before overwriting.

## Extracting `fileId` from the URL

From any Google Sheets link, take the part between `/d/` and the next `/`:
`https://docs.google.com/spreadsheets/d/<fileId>/edit?gid=...` → `<fileId>`.

`gid` (if any) is only a hint for the tab name. **Never** filter by it: `read_file_content` returns the **whole** spreadsheet (every tab/section) as markdown, not split by gid.

## Parsing the action from $ARGUMENTS

### `add --sprint "<name>" --url "<url>"`
1. Extract `fileId` from `<url>` per the rule above.
2. Read the registry (if any), set/overwrite key `<name>` = `{url, fileId, addedAt}`, write the file back with Write/Edit.
3. Confirm briefly: which sprint was saved, with which fileId.

### `sprints`
Read the registry, print a table `Sprint | fileId | Added at`. If empty, report "Chưa có sprint nào được lưu — dùng `add` trước."

### `sync --sprint "<name>" --dev "<...>" [--save <path>]`
1. Read the registry, find `<name>`. Not found → report an error suggesting `sprints` to list, or `add` to create.
2. Take the `fileId`, continue with "Common processing once fileId is known" below.

### `sync --url "<url>" --dev "<...>" [--save <path>]`
1. Extract `fileId` from `<url>`.
2. Continue with the common processing. After returning results, lightly suggest (optional): "Muốn lưu link này cho lần sau? Dùng `/nqdev:tracker-gs-sync add --sprint \"<name>\" --url \"<url>\"`".

If `--dev` is missing: stop and report `Thiếu --dev. Ví dụ: /nqdev:tracker-gs-sync sync --sprint "Sprint X" --dev "Quý"`.

## Common processing once `fileId` is known

1. Call `mcp__claude_ai_Google_Drive__read_file_content` with `fileId`.
   If the tool is not in the session (Google Drive connector off): stop and tell the user to enable the Google Drive connector in claude.ai (Settings → Connectors), then rerun. Never fall back to another way of reading.
2. On error (401 / "Requested entity was not found" / not found):
   stop and state clearly: the sheet is not shared with the Google account connected to the Drive integration.
   Suggest: share the sheet as Viewer with that account, or switch to "Anyone with the link", then rerun.
   **Never** try `search_files` to guess another fileId: not finding the right file means no access.
3. The content is markdown with several tables (one or more per sprint/section). Find the table(s) whose header has columns like `STT`, `Mô tả`, `DEV` (or `Dev`), `Trạng thái` together: these are the issue/bug tables to filter. Skip other task-tracking tables (columns `Developer`, `Testcase`, `Est (day)`...) unless the user asks otherwise.
4. For each name in `--dev "<name>[,<name>...]"` (split by comma, trim spaces): keep a row if the DEV column **contains** that name (case-insensitive substring), so combined cells like `"Quý & Phúc"` match when filtering by `Quý` or `Phúc`.
5. Skip empty rows (no Mô tả and no DEV).

## Output

- Print a table `STT | Mô tả | DEV | Trạng thái` (add a `Ghi chú`/`Dev note` column if the user wants more detail).
- Below the table: total issues found and a breakdown by Trạng thái (e.g. To do: 3, Test Environment: 17, Done: 3...).
- No issue matches `--dev`: report clearly "Không tìm thấy issue nào gán cho <dev>"; never silently return an empty table.
- With `--save <path>`: write the whole table + summary to `<path>` (Write), then confirm it was saved.

Write all user-facing output in Vietnamese; keep technical terms in English.

## Examples

```
/nqdev:tracker-gs-sync add --sprint "<dự-án> Sprint 17/7-31/7" --url "https://docs.google.com/spreadsheets/d/<fileId>/edit?gid=<gid>#gid=<gid>"
/nqdev:tracker-gs-sync sprints
/nqdev:tracker-gs-sync sync --sprint "<dự-án> Sprint 17/7-31/7" --dev "Quý"
/nqdev:tracker-gs-sync sync --url "https://docs.google.com/spreadsheets/d/<fileId>" --dev "Quý,Phúc" --save "sprint-issues.md"
```
