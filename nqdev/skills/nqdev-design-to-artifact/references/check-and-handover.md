# Checking, handover, comparing with real code

Load with `--check`, or when the user mentions handover, comparing with the real UI, or editing the real repo.

## `--check` mode (read-only prototype check)

Used to find out what is wrong with the prototype set **without editing, rebuilding, publishing or running the app**.

1. Without `docs/prototype/_gen/` (and no `_gen/interact.py` in the project), report "chưa có bộ prototype để kiểm tra" and stop. No scaffolding, no files.
2. Run `python3 docs/prototype/_gen/check.py` (if the project's own builder has no `check.py`, run `interact.py --all --dry`, `lint_theme.py` if present, and scan manually as below). It covers:
   - **Buttons, behavior, canvas, output**: buttons without behavior, behavior not matching any button, wrong `goto`/`toggle` targets, screens not declared in `canvas.json`, `project/*.dc.html` missing or **stale vs. source** (`--dry` compares with a fresh build without writing);
   - **Theme drift**: gradients, colored shadows, radii, font weights, colors outside tokens (`lint_theme.py`); approximate tokens need product-owner confirmation;
   - **Clean UI**: long text visible on the interface, `Lorem`, `TODO` (ignoring comments, scripts, styles and the `system-design` screen);
   - **Publish** (informational): screens changed since the last publish, or "chưa publish".
3. Also check by eye what the script cannot: do the `system-design` screen and `docs/specs/ui-ux.md` still match the tokens in `frame.html`, does the set have all 8 System Design blocks, does `.theme.json` match the theme in the sources.
   - **Traceability** (only when the repo has `docs/brd/`): business screens missing the `<!--traces: ...-->` line; codes in `traces` not in the BRD (changed or dropped); the "Truy vết màn ↔ UC/AC" table in `docs/specs/ui-ux.md` out of sync with sources. The `system-design` screen needs no `traces`. Screens made before 3.4.0 or not based on any BRD are reported at info level (listed for the user to tag if wanted), not as errors.
4. Summary report: issue count per group, each with file and line, then **fix suggestions** (e.g. "dựng lại: `interact.py <màn>`", "thêm hành vi cho nút X trong `actions.py`"). Never fix yourself; the user can ask in a later turn.
5. `--check` with `--publish`, `--unpublish` or `--revert-design`: ask one question about which to do; never both. With a brief: ignore the brief and say so.
6. Do not check the real app's UI; that is "Comparing the real UI with the prototype" and only on request.

## Handover to real code

When the prototype is done (the user says the design is final, or you just finished a round), **propose** a plan and Jira to update the real UI per the prototype. One sentence only; **never create them** without the user's consent.

If the user agrees:
1. **Plan** via the `nqdev-write-plan` skill (bundled with the `nqdev` plugin, loaded via `Skill`); if it cannot be loaded, use the plan template of `nqdev-task-flow` (`references/feature.md` of the `nqdev-task-flow` skill, next to this skill in the same `skills/` folder). Split tasks by layer: tokens and fonts, `components/ui`, layout, each screen group, docs, QA. Each task has an hour estimate (0.5 steps, AI-works/DEV-reviews model as in `nqdev-requirement-estimator`) and risks.
2. **Jira** (optional): use the `jira-nqdev-insight-create-issue` skill if available; otherwise `/nqdev:tracker-jira-nqdev create` (needs `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`); if neither, skip this step. Ask first: one umbrella issue or several, and which sprint. Create nothing before getting answers.
3. Parts without a prototype (e.g. dark mode) get a **separate** plan and issue, never crammed into the main issue.
4. If none of the skills above is in the session, say so, draft the plan with the structure above and ask the user how to create issues.

## Comparing the real UI with the prototype

Only when the user asks for it (unlike R7 of `--revert-design`, which compares the restored UI with the product).

1. **Run the real app with Playwright** (or the session's browser tool), local/dev only. Mock APIs per the project's envelope (e.g. `{"success": true, "data": ...}`), set the login session via `localStorage`. State the command before running; if config is missing, ask, never fix it yourself.
2. **Compare pixels with `getBoundingClientRect`** (and computed style when needed) between matching elements of the app and the prototype. Serve the prototype via `python3 -m http.server`, with a cache-busting query (e.g. `?v=<timestamp>`). Differences of 1px or more are recorded: element, app value, prototype value.
3. **Checklist** (items that cannot be done are recorded "chưa kiểm tra" with a reason):
   - [ ] responsive below 768px (e.g. 375px), look for horizontal overflow;
   - [ ] dialogs;
   - [ ] screens without a prototype;
   - [ ] dark mode (if the app supports it);
   - [ ] API port in `.env.local` matches the running mock/server;
   - [ ] loading, empty, error states.
4. **If a mock causes false errors, fix the mock first**, rerun, then conclude it is a code bug. Never report code bugs while the mock is still wrong.
5. Results: a mismatch table (screen, element, app, prototype), a "chưa kiểm tra" list. Edit app code only when the user asks, per "Rules for working with the real repo".
6. Screenshots and test-run data go to a temp folder, never `docs/prototype/`. Stop started processes when done.

## Rules for working with the real repo

Apply when editing the project's app code, docs or Jira (handover, comparison, re-theming touching files outside `docs/prototype/`):

1. **Never commit yourself.** If the repo has submodules, state there are **two separate commits** (submodule and parent repo) and ask for each.
2. **Scripted bulk edits must be verified**: dry run first (list the changes), check background context before changing colors (e.g. `text-blue-100` on a blue background must not become a faded primary), rerun checks after editing. If unsure of context, skip that spot and list it for manual review.
3. **At the end of each round**, update plan and Jira status (if any), and state clearly **what is not done**.
