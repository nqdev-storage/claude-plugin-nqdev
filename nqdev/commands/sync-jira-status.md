---
description: Updates Jira from the work done (transition tasks, comment results, create tasks for untracked work). Needs JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN
argument-hint: "[EPIC-KEY hoặc KEY,KEY | trống = suy ra từ plans/ và git log]"
allowed-tools: Bash(curl:*), Bash(git:*), Bash(date:*), Bash(python3:*), Bash(printenv:*), Read, Grep
model: haiku
---

# Update Jira status

Input (may be empty): `$ARGUMENTS`

## Safety rules
- Use env vars `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`. Check before the first API call with `printenv JIRA_BASE_URL JIRA_EMAIL` and `printenv JIRA_API_TOKEN > /dev/null` (exit code only, never print the token). If any is missing, stop and name it. **Never print or write the token to chat or files, never ask for the token in chat.**
- Transition only with **evidence** (commit, passing tests, user confirmation). Without evidence, only comment or leave as is.
- Work the user must do (publish, test on another machine) is never moved to Done automatically.
- Creating issues, transitioning, commenting and creating versions write to an external system: **always** present the planned change table (Step 2b) and wait for explicit user confirmation before writing, even for 1 issue. Do only the approved rows.

## Step 1. Determine scope
1. `$ARGUMENTS` has a `KEY`: use it; an `EPIC-KEY`: take its child issues. Empty: find `[A-Z]+-\d+` keys in `plans/*.md` and `git log -30 --format=%s%n%b`, propose the most frequent epic with evidence, and **ask the user to confirm the epic** before going on.
2. Fetch the list (API v3, endpoint `search/jql`, not the removed old `/search`):
```bash
curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" -G "$JIRA_BASE_URL/rest/api/3/search/jql" \
  --data-urlencode 'jql=parent = EPIC OR key = EPIC ORDER BY key' --data-urlencode 'fields=summary,status,issuetype' --data-urlencode 'maxResults=50'
```

## Step 2. Match work to issues
- Collect work done from `git log` (since the last Jira update, or the last 20 commits), the latest "Cập nhật" section in `plans/`, and the session.
- Match each item to an issue; items **without an issue** get a proposal to create one (Step 4).
- Per issue record: current status, target status, evidence, remaining work.

## Step 2b. Ask before writing
Present a table `Key (hoặc "mới") | Việc | Thay đổi dự kiến (tạo / chuyển A -> B / comment / tạo version) | Bằng chứng`, then stop for user approval. Rows the user drops are not done. Without a clear answer, write nothing.

## Step 3. Transition and comment
- Get the issue's real transition id (ids differ per project, never guess):
```bash
curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" "$JIRA_BASE_URL/rest/api/3/issue/KEY/transitions"
curl -s -u "$JIRA_EMAIL:$JIRA_API_TOKEN" -H 'Content-Type: application/json' -X POST -d '{"transition":{"id":"<ID>"}}' "$JIRA_BASE_URL/rest/api/3/issue/KEY/transitions"
```
- Comments use ADF (API v3 rejects raw strings): `{"body":{"type":"doc","version":1,"content":[{"type":"paragraph","content":[{"type":"text","text":"..."}]}]}}`, POST to `/rest/api/3/issue/KEY/comment`.
- Comment content (in Vietnamese): what was done, short commit hash, test results, **remaining work and limitations**; no real data or secrets. Check the HTTP code (201/204); on error report it, never treat as success.
- Build the body with `python3` + `urllib` or `curl --data @-` to avoid quoting issues with Vietnamese text.

## Step 4. Create issues for untracked work
Create only issues approved in Step 2b. Follow the conventions of `/nqdev:tracker-jira-nqdev` (`create` section): type `Task`, link the Epic (company-managed projects use the "Epic Link" field, id via `GET /rest/api/3/field`; team-managed use `parent`), the **active Sprint** (agile API `board/<id>/sprint?state=active`, the "Sprint" field takes a numeric id) and fixVersion `Tháng MM/YYYY` of the current month (`date +"Tháng %m/%Y"`; if an unpadded version exists use it, never create a duplicate; if no version matches, ask the user before creating). Description in ADF, citing related commits/plans. Move to Done only with evidence and an approved row.

## Step 5. Report
Table `Key | Tóm tắt | Trạng thái cũ -> mới | Ghi chú`. Finally state: issues still open and why (what the user must do), when the epic should close. Say clearly if any issue was unchanged for lack of evidence.

Write all user-facing output in Vietnamese; keep technical terms in English.
