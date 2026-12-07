# Mode `init`: project setup

Input (optional): project description, meeting notes or initial requirement documents.

## Steps

Every step stops for approval when done (see SKILL.md, "Approval point").

| Step (`--from`) | Type | Work | Output | Cần duyệt gì |
|---|---|---|---|---|
| `rules` | Call skill `nqdev-init-agents` | Create `CLAUDE.md`, `.claudeignore`, `.claude/rules/code-rules.md`; never overwrite existing files | AI guidance files | Do the rules fit the project: tech stack, build/test commands, DB and git rules |
| `brd` | Call skill `nqdev-brd-prd-writer` | Write the BRD one module at a time. Without input, ask whether to do this step | `docs/brd/<module>.md` | Each BRD: approve one module before writing the next |
| `estimate` | Call skill `nqdev-requirement-estimator` | Estimate the whole project from approved BRDs | Estimate table in the conversation | Settle the MVP phase |

## Dấu hiệu đã xong

| Step | Signal |
|---|---|
| `rules` | `.claude/rules/code-rules.md` or `CLAUDE.md` exists |
| `brd` | Files exist in `docs/brd/` |

End: suggest starting the first MVP feature with `/nqdev:nqdev-task-flow feature docs/brd/<module>.md --from=plan`.
