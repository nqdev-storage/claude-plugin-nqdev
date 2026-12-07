# Publishing, removing the canvas and version tracking

Load with `--publish`, `--unpublish` or `--update`.

## Stop locally (default) or publish (only with `--publish`)

**Without `--publish`:** stop here, **never call `Artifact`**. Give the `project/<màn>.dc.html` paths, a 1–2 sentence summary, and remind the user to keep editing or rerun with `--publish`. Edit requests go back to the source.

**With `--publish`** (that is the user's consent; do not ask again). Screens must be built and checked (`check.py`, or a clean `interact.py --all --strict`). Without a brief and without `--revert-design`, publish what is already built; if no screens exist, say so and suggest creating them first.

1. **Pick the target canvas:** `--update=<url>` → `url` saved in `.artifact.json` → none.
2. **No canvas yet (first time):** call `Artifact` with `action: "quickstart"`, `intent: "design"`; pick the **Design** type from the list (`list`, `scope: "types"`); create it with `type_url` + `title` (project name) + `auto_open: "after_first_write"`; read the returned guide (`.dc.html` format, `canvas.json` schema, design system) and adjust sources/frame/`canvas.json` to match if needed, rebuild; then publish to the new `url` with `file_path` = `<gốc>/project/canvas.json`, `root` = `<gốc>`, `files` = **all** `project/*.dc.html`. Write `url` into `.artifact.json`. If the session does not list a Design type, say so, stop locally and ask whether the user wants a single HTML page combining the screens to publish as a regular artifact.
3. **Canvas exists (incremental update):** if this conversation has not read or published that artifact yet, `read` it first (mandatory by the tool). Get the changed screens with `python3 docs/prototype/_gen/interact.py --changed` (if the project's builder has no `--changed`, compare hashes with `published` in `.artifact.json`, or use `git status` on `project/`). Publish with:

| Parameter | Value |
|---|---|
| `url` | the existing canvas |
| `file_path` | `<gốc>/project/canvas.json` |
| `root` | `<gốc>` |
| `files` | **only** the changed `project/*.dc.html` (paths relative to `root`, no leading `/`) |

   Files not sent keep their current server version. Never use `force`.
4. **Conflicts:** the server rejects with the current version, or the canvas HTML differs from what was read. `read` the current version and compare with the build. Distinguish **builder-generated differences** (the block between `<!--proto:begin-->` and `<!--proto:end-->`, ignore) from **real user edits on the canvas** (bring them back into the `_gen/` source and rebuild, so they are not overwritten). If unsure which, ask the user. Republish only after resolving.
5. **Error `page must be .html`** (or Design-style publishing rejected): usually the session is logged into a different account than the canvas owner, so the tool treats the canvas as another account's/organization's. Check the logged-in account and canvas access, log into the owning account and publish again as usual. **Never create a new canvas yourself** and never suggest hosting elsewhere. Distinguish from version conflicts (item 4).
6. **After publishing:**
   - `python3 docs/prototype/_gen/interact.py --record` to record hashes of published screens.
   - Write `version` (from the publish result if any) and `updated` into `.artifact.json`.
   - If the project has a prototype version-tracking document (e.g. `docs/CONTEXT.md`, a UX/UI plan), update the version where a section already exists; otherwise skip, never create files.
   - Check the published version: open the artifact and try the interactive flows with a browser tool if available.
7. **Private by default:** never share or pin unless the user asks.
8. Report in one sentence: how many screens were sent, **created** or **updated an existing canvas**, version. Do not paste the URL again; the artifact card already links it.

**Fallback:** without the `Artifact` tool (OpenCode, or the session has it disabled), say "chưa publish được ở đây", hand over the `project/` folder and explain how to publish when the tool is available. If publishing is rejected for another reason, report the exact reason.

### Checklist for each prototype update
- [ ] Edit sources in `_gen/` (never hand-edit `project/` or the canvas)
- [ ] Update behavior in `actions.py`, button labels matching keys
- [ ] Run the builder, `--strict` clean of warnings
- [ ] Update `canvas.json` (mandatory when adding screens)
- [ ] Theme/token changes: update `frame.html`, the `system-design` screen and `docs/specs/ui-ux.md`, run `lint_theme.py`
- [ ] Check output HTML and the clean UI
- [ ] Publish to the right canvas: correct `url`, `root`, `canvas.json`, changed files only
- [ ] Resolve conflicts if any
- [ ] Check the result on the canvas, interactions work
- [ ] Record hashes, version and tracking docs

## `--unpublish` mode (remove a published canvas)

Used when the user wants the canvas removed from Artifact. Sources remain, so it can be republished later.

1. Read `docs/prototype/.artifact.json` for `url`. Without `url`, report "chưa publish gì để gỡ" and stop. Together with `--publish`, ask which to do; never do both.
2. **Confirm first** (with `AskUserQuestion` if available, otherwise one question): removal is permanent, the link stops working for everyone it was shared with; `_gen/` and `project/` sources are kept. In automated runs (cannot ask), **do not remove**; report and stop, since it cannot be undone.
3. Call `Artifact` with `action: "delete"` and `url`. On error (no permission, already deleted), report the exact reason and leave `.artifact.json` unchanged.
4. Write `.artifact.json` as `{"published": {}, "unpublished": "YYYY-MM-DD"}` (drop `url`, `version` since the canvas is gone; the next `--publish` creates a new canvas per the publish section above).
5. **Keep** `_gen/`, `project/`, `canvas.json`, `.theme.json`; delete no files.
6. Update project docs mentioning the canvas link (README, `plans/`, `docs/`): `Grep` for the old `url`, remove the link or change it to "đã gỡ ngày YYYY-MM-DD", editing only the lines with the link. List the files changed.
7. Report in one sentence: canvas removed, sources intact, `--publish` to put it back.
