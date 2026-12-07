---
description: Queries Jira (Atlassian) via REST API — JQL search, list by project, epic + subtasks, status transitions, create issues (epic/sprint/fix-version/labels/estimate). Hides Done issues from every list result by default.
argument-hint: "menu | search --jql \"...\" [--status \"...\"] | list --project KEY [--status \"...\"] | epic --key KEY [--status \"...\"] | transition --key KEY --status \"...\" | estimate --key KEY --original \"...\" | create --project KEY --summary \"...\" [--type \"...\"] [--description \"...\"] [--epic KEY] [--sprint \"...\" | --no-sprint] [--fix-version \"...\" | --no-fix-version] [--labels \"...\"] [--original \"...\"]"
allowed-tools: Bash(curl:*), Bash(date:*), Bash(printenv:*)
---

# Jira Tracker (nqdev) — $ARGUMENTS

## Step 0 — If $ARGUMENTS is empty or `menu`

Show the menu block below (verbatim, Vietnamese) IMMEDIATELY, then STOP — no API calls, no credential check.

```
📋 /nqdev:tracker-jira-nqdev — Jira Cloud (<your-domain>.atlassian.net)

  menu                                            Hiện menu này
  search --jql "<JQL>" [--status "..."]           Tìm issue theo JQL (API v3: /search/jql)
  list --project <KEY> [--status "..."]           Liệt kê issue theo project
  epic --key <EPIC-KEY> [--status "..."]          Xem epic + toàn bộ children
  transition --key <KEY> --status "<STATUS>"      Chuyển trạng thái issue
  estimate --key <KEY> --original "<DURATION>"    Ghi Time Tracking (Original Estimate)
  create --project <KEY> --summary "<TEXT>" ...   Tạo issue mới (epic/sprint/fix-version/labels/estimate)

Mặc định MỌI lệnh liệt kê (search/list/epic) tự ẩn issue trạng thái Done khỏi kết quả.
Muốn xem cả Done (hoặc lọc đúng 1/nhiều trạng thái cụ thể): thêm --status "Done" hoặc
--status "Done,In Progress" (phân tách bởi dấu phẩy).

Ví dụ:
  /nqdev:tracker-jira-nqdev search --jql 'text ~ "dakia"'
  /nqdev:tracker-jira-nqdev epic --key QUYIT-465
  /nqdev:tracker-jira-nqdev epic --key QUYIT-465 --status "Done"
  /nqdev:tracker-jira-nqdev list --project QUYIT --status "In Progress"
  /nqdev:tracker-jira-nqdev list --project QUYIT --status "Done,Rejected"
  /nqdev:tracker-jira-nqdev estimate --key QUYIT-653 --original "3h"
  /nqdev:tracker-jira-nqdev create --project QUYIT --summary "Thêm export Excel" --epic QUYIT-695 --original "2d"
  (không truyền --sprint/--fix-version => tự gắn Sprint Active và version "Tháng MM/YYYY" của tháng hiện tại;
   ghi đè bằng --sprint "QUYIT Sprint 34" --fix-version "Tháng 09/2026"; bỏ bằng --no-sprint / --no-fix-version)

Cần cấu hình trước: JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN (xem mục "Cấu hình bắt buộc" bên dưới)
```


## Cấu hình bắt buộc (required env vars; NEVER hardcode, NEVER write to files)

- `JIRA_BASE_URL` — required, e.g. `https://<your-domain>.atlassian.net` (no default)
- `JIRA_EMAIL` — email of the Atlassian account owning the token
- `JIRA_API_TOKEN` — create at https://id.atlassian.com/manage-profile/security/api-tokens

Check before the first API call with `printenv JIRA_BASE_URL JIRA_EMAIL` and `printenv JIRA_API_TOKEN > /dev/null` (exit code only, never print the token). If any is missing: stop and ask the user to `export JIRA_EMAIL=... JIRA_API_TOKEN=... JIRA_BASE_URL=...` before continuing.
**Never ask for the token in chat, never echo/log/write the token value to any file.**

## Parsing the action from $ARGUMENTS

(`menu`/empty is handled in Step 0; every action below needs credentials.)

### Default filter: hide Done issues (applies to `search`, `list`, `epic`)

This is the default for every list command and **does not apply** to `transition`/`estimate` (not list actions):

- User passes **no** `--status`: append `AND status != "Done"` to the JQL before calling `search/jql`, hiding finished issues from results.
- User **passes** `--status "<S1>[,<S2>,...]"` (one or more comma-separated statuses, possibly including `Done`): **drop** the hide-Done clause and use `AND status IN ("<S1>", "<S2>", ...)`. This is the only way Done issues reappear; the user must ask for them.
- When the hide-Done filter is active, add a short note below the result table, e.g. `(Đã ẩn N issue Done — dùng --status "Done" để xem)`. No need for an exact N if counting costs an extra API call; a general note is enough.

### `search --jql "<JQL>" [--status "<STATUS>[,...]"]`
Combine the user's JQL with the status clause per the rule above, then call:
```bash
curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" -H "Accept: application/json" \
  --data-urlencode "jql=<JQL> AND status != \"Done\" ORDER BY updated DESC" \
  --data-urlencode "fields=summary,status,issuetype,project,updated" \
  --data-urlencode "maxResults=50" \
  -G "$JIRA_BASE_URL/rest/api/3/search/jql"
```
(replace `AND status != "Done"` with `AND status IN (...)` when `--status` is given). Note: the old endpoint `/rest/api/3/search` is deprecated by Atlassian (returns `410 Gone`); always use `/rest/api/3/search/jql`.

### `list --project <KEY> [--status "<STATUS>[,...]"]`
Build JQL `project = <KEY>` + the status clause per the rule above (default `AND status != "Done"`; with `--status`, `AND status IN ("<S1>", "<S2>", ...)`), then call the same endpoint.

### `epic --key <EPIC-KEY> [--status "<STATUS>[,...]"]`
1. Get the epic's details (always show the epic whatever its status; the hide-Done rule applies only to the children list, not to the epic itself):
   ```bash
   curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" -H "Accept: application/json" \
     "$JIRA_BASE_URL/rest/api/3/issue/<EPIC-KEY>?fields=summary,status,issuetype"
   ```
2. Get children with JQL `parent = <EPIC-KEY>` + the status clause per the rule above (default `AND status != "Done"`), `ORDER BY status`, via the `search/jql` endpoint above.

### `transition --key <ISSUE-KEY> --status "<STATUS-NAME>"`
1. `GET $JIRA_BASE_URL/rest/api/3/issue/<ISSUE-KEY>/transitions`: find the element whose `name` matches `<STATUS-NAME>`, take its `id`.
2. `POST $JIRA_BASE_URL/rest/api/3/issue/<ISSUE-KEY>/transitions` with body `{"transition": {"id": "<id>"}}`.

### `estimate --key <ISSUE-KEY> --original "<DURATION>"`
Writes Time Tracking → Original Estimate (also sets Remaining Estimate to the same value, Jira's default when PUTting `originalEstimate` on an issue with no logged time). `<DURATION>` is a standard Jira duration: `"3h"`, `"1d"`, `"2h 30m"`, `"1d 4h"`... (days convert per the site's time-tracking config, usually 1d = 8h; if unsure, ask the user).
```bash
curl -s -o /dev/null -w "%{http_code}" -u "$JIRA_EMAIL:$JIRA_API_TOKEN" \
  -X PUT -H "Content-Type: application/json" \
  -d "{\"fields\":{\"timetracking\":{\"originalEstimate\":\"<DURATION>\"}}}" \
  "$JIRA_BASE_URL/rest/api/3/issue/<ISSUE-KEY>"
```
Expect HTTP `204` (no body). If the project/issue type has Time Tracking off, Jira returns `400` with an invalid-field error; report that error to the user, never treat it as written. If the user only gives a multi-part free-text "estimated_hours" (e.g. `"~1 (điều tra) + ~2-3 (fix)"` from a `plans/*.md` frontmatter), sum it into one clear number before calling (midpoint of each `~X-Y` range) and state the conversion used in the result; never round silently.

### `create --project <KEY> --summary "<TEXT>" [--type "<ISSUE-TYPE>"] [--description "<TEXT>"] [--epic <EPIC-KEY>] [--sprint "<SPRINT-NAME>" | --no-sprint] [--fix-version "<VERSION-NAME>" | --no-fix-version] [--labels "<L1>,<L2>,..."] [--original "<DURATION>"]`

Creates an issue. No `--sprint` → attach the **active Sprint**; no `--fix-version` → attach version **`Tháng MM/YYYY`** of the current month (see items 3, 4). `--type` defaults to `Task`. Build the JSON body for `POST $JIRA_BASE_URL/rest/api/3/issue` from the optional fields below; omit the key entirely for any field not given, never set empty values:

1. **`description`** (if given): API v3 requires ADF, not plain text; minimal wrapper:
   ```json
   {"type": "doc", "version": 1, "content": [{"type": "paragraph", "content": [{"type": "text", "text": "<TEXT>"}]}]}
   ```

2. **`--epic <EPIC-KEY>`** (Epic Link): Jira Cloud projects come in 2 management styles; determine which first:
   ```bash
   curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" "$JIRA_BASE_URL/rest/api/3/project/<KEY>?fields=style"
   ```
   - `style` = `"next-gen"` (team-managed) → set `fields.parent = {"key": "<EPIC-KEY>"}`.
   - `style` = `"classic"` (company-managed) → find the "Epic Link" field id:
     ```bash
     curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" "$JIRA_BASE_URL/rest/api/3/field"
     ```
     filter `name == "Epic Link"`, take `id` (`customfield_XXXXX`), set `fields[<id>] = "<EPIC-KEY>"`.

3. **`--sprint "<SPRINT-NAME>"`** — **defaults to the active Sprint** when `--sprint` is NOT given (for no sprint: pass `--no-sprint`). Sprint is always a custom field regardless of classic/next-gen, and takes the sprint's **numeric id**, not its name:
   ```bash
   curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" "$JIRA_BASE_URL/rest/agile/1.0/board?projectKeyOrId=<KEY>"
   # take the first board id in values[]
   curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" "$JIRA_BASE_URL/rest/agile/1.0/board/<BOARD-ID>/sprint?state=active,future,closed"
   # find values[].name == "<SPRINT-NAME>", take id
   ```
   Find the "Sprint" field id via `GET /rest/api/3/field` (filter `name == "Sprint"`) as for Epic Link, then `fields[<sprint-field-id>] = <sprint-id>` (integer, not string). If Jira returns `400` saying the field needs an array, retry with `[<sprint-id>]`. If no sprint name matches: stop with a clear error (wrong sprint name or project not on this board); never silently create the issue without a sprint.

   **Without `--sprint`:** take the active sprint instead of searching by name:
   ```bash
   curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" "$JIRA_BASE_URL/rest/agile/1.0/board/<BOARD-ID>/sprint?state=active"
   ```
   Use `values[0].id` (with several boards or active sprints, prefer the board with an active sprint; with several active sprints pick the latest `startDate` and say which). If **no sprint is active**: still create the issue WITHOUT a sprint and state this in the result (never silently). Always print the attached sprint name (or "không gắn sprint").

4. **`--fix-version "<VERSION-NAME>"`** — **defaults to the current month's version**, format `Tháng MM/YYYY` (MM always 2 digits, e.g. `Tháng 09/2026`, `Tháng 10/2026`) when `--fix-version` is NOT given (to omit: `--no-fix-version`). Get the current month/year with `date +"Tháng %m/%Y"` (local machine time). Look for a project version whose `name` matches; for months 1–9, if `Tháng 09/2026` is absent but an unpadded one (`Tháng 9/2026`) exists, use it, never create a duplicate. If neither exists, **ask the user** whether to create the new version (format `Tháng MM/YYYY`); create it per the step below only if they agree, otherwise create the issue without fixVersion. Check existing versions:
   ```bash
   curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" "$JIRA_BASE_URL/rest/api/3/project/<KEY>/versions"
   ```
   If the user agrees, create the version before the issue:
   ```bash
   curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" -H "Content-Type: application/json" -X POST \
     -d "{\"name\":\"<VERSION-NAME>\",\"project\":\"<KEY>\"}" "$JIRA_BASE_URL/rest/api/3/version"
   ```
   Set `fields.fixVersions = [{"name": "<VERSION-NAME>"}]`.

5. **`--labels "<L1>,<L2>,..."`**: split by comma, trim spaces, `fields.labels = ["<L1>", "<L2>", ...]`.

6. **`--original "<DURATION>"`**: same as the `estimate` action: `fields.timetracking.originalEstimate = "<DURATION>"`.

7. Create the issue:
   ```bash
   curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" -H "Content-Type: application/json" -X POST \
     -d @- "$JIRA_BASE_URL/rest/api/3/issue" <<'EOF'
   {"fields": {"project": {"key": "<KEY>"}, "issuetype": {"name": "<TYPE>"}, "summary": "<TEXT>", ...}}
   EOF
   ```
   Success returns `201` with the new issue `key`: print `<NEW-KEY>` and the link `$JIRA_BASE_URL/browse/<NEW-KEY>`.
   On `400`: read `errors`/`errorMessages` in the response and state which field was rejected (issue type missing, wrong sprint field id, no permission to create versions...); never report success without a returned `key`.

## Output

Present results as a table `Key | Summary | Status | Type`. If nothing matches, report "Không tìm thấy issue nào khớp" instead of skipping silently. When the hide-Done rule is active (no `--status`), add the note line below the table as described in "Default filter" above.

Write all user-facing output in Vietnamese; keep technical terms in English.

## Examples (Dakia One / QuyIT Platform)

```
/nqdev:tracker-jira-nqdev search --jql 'text ~ "dakia"'
/nqdev:tracker-jira-nqdev epic --key QUYIT-465
/nqdev:tracker-jira-nqdev epic --key QUYIT-465 --status "Done"
/nqdev:tracker-jira-nqdev list --project QUYIT --status "In Progress"
```
