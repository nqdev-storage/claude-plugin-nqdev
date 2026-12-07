# Mode `bugfix`: bug fix

Input: error message, stack trace, description of wrong behavior, or issue code. If the first three are all missing, ask exactly one question: how and where does the error happen.

## Steps

Every step stops for approval when done (see SKILL.md, "Approval point").

| Step (`--from`) | Type | Work | Output | Cần duyệt gì |
|---|---|---|---|---|
| `fix` | Handover `nqdev-bug-fixer` | Print the fix command and stop | Changes in the repo | After the user returns: root cause and `git diff --stat`, is the fix tight |
| `test` | Do it yourself | Run the project's test command (found as in `feature` mode) | Test results | Test results. If tests fail, propose going back to `fix` |
| `review` | Call skill `nqdev-code-review` | Review only the fix's changes | Issue table | Issue table. If Chặn issues remain, propose going back to `fix`. Never edit code yourself |
| `mr` | Call skill `nqdev-merge-request-writer` | Draft commit message and MR description, stating the root cause | Text in the conversation | Are the commit message and MR description right |
| `ship` | Handover `/nqdev:sync-status` | Print the closing command and stop | Commit | After the user returns: commit exists, workflow ends |

Sample handover commands:

```
/nqdev:nqdev-bug-fixer <dán nguyên thông báo lỗi hoặc stack trace>
/nqdev:sync-status --no-push
```

After each command, the user returns with `/nqdev:nqdev-task-flow bugfix --from=<bước kế>`.

## Dấu hiệu đã xong

| Step | Signal |
|---|---|
| `fix` | `git status` shows changes, including new or edited test files |
| `ship` | No uncommitted changes remain |

Severe bugs or fixes touching many places: suggest running `feature` from the `plan` step instead of `bugfix`.
