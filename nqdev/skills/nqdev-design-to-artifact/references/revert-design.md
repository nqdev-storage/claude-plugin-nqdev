# --revert-design mode

Load with `--revert-design[=<path|feature>]`. Goal: the project has UI but no design. Restore the existing UI into complete interactive screens that LOOK LIKE the original UI, via the `_gen` architecture (see source-layout.md). Do not invent or beautify unless the user asks. Restored screens share the prototype set, `canvas.json` and canvas with every other design.

## Expected results
- Each screen is usable on open (HTML, CSS, JS via `actions.py`): hover/focus/disabled/error/empty states as in the original UI, buttons with the original text, navigation to the right targets via `goto`, consistent shared layout (prefer `frame.html` + `frag/`), realistic sample data, backend simulated with mock responses, login simulated with fictional accounts.
- Scope: the argument if given; otherwise a light scan (a few Glob/Grep calls) of UI files and routing/menu files, map the navigation and let the user choose. A chosen screen pulls in directly related screens (detail, edit, create) so flows do not dead-end; say which screens were pulled in. More than 5 screens: work in rounds.
- A comment at the top of each source records its origin (path in the repo) and what was simplified.
- Text currently shown in the original UI stays faithful, including existing descriptive passages: list them in the summary and ask whether to remove them.
- Never copy real data, secrets, tokens, connection strings, real emails or phone numbers into sources.
- If the original UI uses a UI library, emulate it with HTML/CSS; plain CSS libraries may load from an allowed CDN.

## Comparing with the running product (when runnable)
Goal: the restored UI, screen relationships and click events match the real product. This produces large outputs (screenshots, DOM); if the environment has subagents, delegate to one and receive only the match/mismatch table.
- Take the run command from README, CLAUDE.md, package.json, launchSettings, docker-compose; only existing dev/local commands. State the command before running; ask first if dependencies must be installed or config is missing.
- Local/dev only, no production or real secrets. Never trigger write/delete/send/payment actions on real data: read the handler code instead.
- For each screen compare layout, style (computed style when needed), states and the result of each click between the product and `project/<màn>.dc.html`. On mismatch, fix the `_gen/` source and rebuild, at most 2 rounds; remaining mismatches go into the summary.
- Screenshots and data seen while running are for comparison only, kept in a temp folder, never in `docs/prototype/`. Stop processes when done.
- Not runnable: compare from code and state "chưa đối chiếu với sản phẩm đang chạy" with the reason.

## Finish
Stop locally by default; with `--publish` follow publish.md. Login/payment screens or real-brand screens: use a fictional brand when publishing, or keep them local. Summary: screens restored (and pulled-in screens), flows connected, comparison results (run or not, number matched/mismatched), simplifications.
