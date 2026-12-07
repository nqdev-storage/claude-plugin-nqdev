# Mode `release`: release preparation

Input: release range, e.g. `v1.2.0..HEAD`. If absent, use the latest tag to `HEAD` (`git describe --tags --abbrev=0`) and ask for confirmation; if the repo has no tags, ask for the start point.

## Steps

Every step stops for approval when done (see SKILL.md, "Approval point").

| Step (`--from`) | Type | Work | Output | Cần duyệt gì |
|---|---|---|---|---|
| `review` | Call skill `nqdev-code-review` | Review all changes in range, prioritizing DB, authorization, public APIs | Issue table | Issue table. If Chặn issues remain, propose stopping the release. Never edit code yourself |
| `notes` | Call skill `nqdev-release-note-writer` | Draft release notes and deploy checklist (migrations, config, rollback) | Release notes and checklist | Are the release notes and checklist complete |
| `ship` | Handover `/nqdev:sync-status` | Print the closing command and stop | Commit | After the user returns: commit exists, workflow ends |

Sample handover command:

```
/nqdev:sync-status --no-push
```

Never create tags or deploy. End with the list of tasks for the user: create the tag, run migrations (DBA), deploy per the checklist.

If the diff is too large for one review: review by module, high-risk parts first, and state what was not reviewed in the report.
