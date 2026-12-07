# Source structure and builder

Load when building a prototype set for the first time, adding screens or editing button behavior. Behavior types and examples are documented in the header comments of `_gen/actions.py` and `_gen/interact.py`: read them there, not repeated here.

### Prototype root

1. Detect an existing builder: `Glob` for `**/_gen/interact.py` (excluding `node_modules`, `.git`). **Found** → the parent of `_gen/` is the prototype root. Use the project's builder as is, **never overwrite any file in `_gen/`**. The build command comes from the project's README or `CLAUDE.md`, otherwise `python <gốc>/_gen/interact.py <màn>`. Several roots found → ask which.
2. **Not found** → the default root is `./docs/prototype/`. Create the folder if missing (`mkdir -p docs/prototype`), then copy the sample builder next to this skill's `SKILL.md` without overwriting: `cp -rn "<gốc skill>/templates/_gen" docs/prototype/_gen`, where `<gốc skill>` is the skill's root folder (the *Base directory for this skill* line Claude Code shows when loading the skill), i.e. the folder containing this `SKILL.md`. If `templates/_gen` is not found, stop and report; never rewrite the builder yourself. Also create `_gen/orig/`, `_gen/frag/` (if missing).
3. The sample builder uses only the Python 3 standard library. Without Python on the machine, report it, do not install it, and stop at the build step.

Paths below (`docs/prototype/...`) are relative to the prototype root; substitute the real root if different.

### Components

```text
docs/prototype/                  (prototype root)
├── _gen/                        official editable sources
│   ├── orig/<màn>.dc.html       full layout of a screen
│   ├── frag/<màn>.html          the screen's own UI part, merged into the shared frame
│   ├── frame.html               shared frame (header, sidebar, theme) for frag-built screens
│   ├── build.py                 merges frag into frame
│   ├── actions.py               button behavior, keyed by the button's DISPLAY TEXT
│   ├── interact.py              merges layout + behavior into complete screens
│   ├── icons.py                 table action buttons -> icons
│   ├── check.py                 combined read-only check (used by --check)
│   ├── lint_theme.py            theme drift scan (gradients, colored shadows, radii, weights, off-token colors)
│   └── frag/system-design.html  mandatory System Design screen (see references/system-design.md)
├── project/
│   ├── <màn>.dc.html            output for publishing. Never hand-edit
│   └── canvas.json              list of screens on the canvas
├── .artifact.json               canvas link, version, hashes of published files
└── .theme.json                  theme of the whole set (with --themes)
```

| Component | Role |
|---|---|
| `_gen/orig/<màn>.dc.html` | Full screen layout (screens with their own layout, or UI restored by `--revert-design`) |
| `_gen/frag/<màn>.html` + `frame.html` + `build.py` | Screens using the shared frame: write only the content, title declared with `<!--title: ...-->` at the top |
| `<!--traces: UC-..., AC-...-->` | BRD UC/AC codes the screen satisfies, right below `title` (frag) or at the top (orig). Only with a BRD (see "BRD traceability" in `SKILL.md`). The builder does not read this line; it is carried into the output HTML but not shown on the UI, so it holds only codes, no notes |
| `_gen/actions.py` | Declares behavior: open dialogs, inputs, toggle regions, toasts, simulated responses after actions, screen navigation |
| `_gen/interact.py` | Attaches behavior to buttons by display text, wraps show/hide regions, injects dialogs and interaction code, turns table buttons into icons, outputs complete HTML per screen |
| `_gen/icons.py` | Icon convention for table buttons (view, edit, delete, download, copy, approve) |
| `project/<màn>.dc.html` | Output HTML to publish |
| `project/canvas.json` | Declares screens on the canvas: title, position, size, order, design-system link |
| `.artifact.json` | `{ "url": "...", "version": "...", "updated": "YYYY-MM-DD", "published": { "<màn>.dc.html": "<băm>" } }`. `published` is written by `interact.py --record` |

**Interaction behavior (`actions.py`)** types: `modal` (dialog with inputs, required checks, loading state, success or error message), `confirm` (confirm dangerous actions), `toggle` (show/hide regions declared with `<!--region:tên-->...<!--/region-->`, add `hidden` after the name to hide by default), `toast`, `goto` (navigate), `close`. Details and examples are in the header comment of `actions.py`. More complex behavior (sorting, filtering, pagination) goes in a `<script>` inside the source.

**Button labels are the link keys.** Since behavior is keyed by button text, renaming a button without renaming its key in `actions.py` loses the interaction. `interact.py` warns both ways: buttons without behavior, and behavior matching no button. `--strict` turns warnings into errors as a pre-publish gate. It also warns when a screen is not declared in `canvas.json`.

**`project/canvas.json`.** The schema is defined by the Artifact canvas (Design type); **never invent it**. If the file exists, add entries for new screens by copying the structure of an existing entry. If not, take the schema from the guide returned when the canvas is first created (see publish.md). Adding an HTML file is not enough to add a screen to the canvas: it must be declared in `canvas.json`.

### Principles

1. **One official editable source.** Edit in `_gen/`, rebuild, publish. Never edit `project/*.dc.html` or the canvas HTML directly; the next build overwrites them.
2. **Separate UI from behavior.** Layouts and fragments in `orig/`, `frag/`; behavior in `actions.py`.
3. **Publish only what changed.** Send only changed screens and keep `canvas.json` in sync with the canvas structure.
4. **Never ignore conflicts.** If the server reports the canvas HTML differs from what was read, read the current version, compare and resolve before republishing.
5. **Track versions.** Each publish creates a new version; record it afterwards.

## Building a screen

- Screen slug: lowercase joined with `-`, fixed so the screen keeps its place. If the slug exists and the brief is a new design, ask whether to overwrite or use a new slug (in automated runs use a new slug and say so); when continuing work on that same screen, no need to ask.
- Write `_gen/orig/<màn>.dc.html` or `_gen/frag/<màn>.html` (shared frame), with the `<!--traces: ...-->` line when a BRD exists. The `.dc.html` format and frame follow the Design type's guide if available; otherwise self-contained HTML (CSS in `<style>`, libraries only from allowed CDNs: cdnjs, jsdelivr, unpkg).
- If the set has no `system-design` screen, build it first (see `references/system-design.md`) so every screen shares the tokens and components in `frame.html`.
- Declare behavior for every button in `actions.py` using the exact button text. Buttons that only illustrate style, without interaction, get `data-proto="skip"`. Table buttons use labels listed in `icons.py` to become icons.
- Build: `python3 docs/prototype/_gen/interact.py <màn>` (or `--all`). Warning "nút chưa có hành vi" → add behavior; "hành vi không khớp nút" → rename the key to the new label; "màn chưa có trong canvas.json" → add an entry to `canvas.json`.
- Before showing the user or publishing: `python3 docs/prototype/_gen/check.py` (buttons/behavior, canvas, stale output, theme drift, clean UI).

## Inputs with an (i) button and tooltip

Inputs (text, textarea, select, search) that **really need explanation** use the pattern in `_gen/frame.html`; other inputs use a plain `<label>`, no (i). The sample markup below is Vietnamese product text:

```html
<div class="field">
  <div class="field-label"><label for="id">Tên ô</label>
    <span class="info"><button type="button" class="info-btn" aria-label="Gợi ý cho ô Tên ô" aria-describedby="id-tip">i</button>
    <span role="tooltip" id="id-tip">Gợi ý ngắn về nội dung cần nhập.</span></span></div>
  <input id="id" class="input">
</div>
```

- The tooltip shows on hover, keyboard focus or touch; Esc or clicking outside closes it. The logic lives in the frame's CSS and script; no `actions.py` declaration needed (`interact.py` skips `.info-btn` buttons).
- Add (i) only when the field has a hard-to-guess format, a business rule or a non-obvious consequence (e.g. tax code, limit, reconciliation period). Not when the label and placeholder are clear enough (Name, Email, Notes); a screen usually has 0-3 (i) buttons. Never repeat the label verbatim in the tooltip.
- Tooltip content is short product text (one sentence stating what to enter or an example), not a feature description. The tooltip `id` must be unique on the screen.
- The (i) button is at least 24px; the tooltip is hoverable (no `pointer-events: none`) and flips right or down at edges (`is-end`, `is-below`); the button border uses `--text-2` for 3:1 contrast.
- Collapsed options cards hide only the **inputs**, keeping the label row with (i). Never place the label and (i) inside a `<!--region:... hidden-->` region. A working example is on the `system-design` screen (`data-sd-fold`).
- Checkboxes, radios and toggles have no (i) by default; add one when the user asks.
