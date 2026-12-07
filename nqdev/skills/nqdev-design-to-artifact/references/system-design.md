# System Design screen (mandatory)

Load when initializing a prototype set, when the set has no `system-design` screen, when changing theme or tokens, and at handover.

Every prototype set **must** have a standalone **System Design** screen (slug `system-design`, source `_gen/frag/system-design.html`, declared in `canvas.json` like any screen). It is the UI standards reference, the component test bench and the technical handover document.

## Source of truth

- **Tokens and component classes live in `_gen/frame.html`** (CSS variables in `:root`, dark mode, classes `.t-*`, `.btn*`, `.input`, `.badge`, `.alert`, `.table`, `.skeleton`...). Every screen using the shared frame reuses them.
- The System Design screen **only displays** those tokens and classes: hex codes, type metrics and token values are read via `getComputedStyle`, so no hard-coded hex on the screen. Changing a token means editing `frame.html` and rebuilding.
- Screens using `orig/` sources (own layout, no frame) must use the same token variable names; check with `lint_theme.py`.

## Required content (8 blocks)

1. **Color and design tokens**: Brand (Primary, Secondary, Accent, each with default, hover, active, light background); Neutrals (page background, surface, border, text primary, text secondary, muted); Semantic (success, warning, danger, info and light backgrounds); Elevation (`shadow-sm/md/lg/xl`); Border radius (`none, sm, md, lg, xl, full`).
2. **Typography**: font family; Display, H1–H6, Subtitle, Body Large/Regular/Small, Caption, Overline, each with sample text and `font-size / line-height / font-weight`.
3. **Form controls**: Buttons (Primary, Secondary, Outline, Ghost, Link, Danger; sm, md, lg; Default, Hover, Active, Focus ring, Disabled, Loading with spinner); Inputs (text, textarea, select, search; Default, Hover, Focus, Disabled, Error with message); Input with (i) button and tooltip (hover/focus/touch, Esc closes, still visible when the options card is collapsed); Checkbox, Radio, Toggle (checked, unchecked, indeterminate, disabled).
4. **Icons and avatars**: core icons at 16/20/24/32px; avatars XS 24, SM 32, MD 40, LG 48, XL 64, round and rounded-square, with online/offline/busy status dots.
5. **Base components**: badge/tag (solid, soft, outline, removable); alert (success, warning, error, info) and toast; tabs (underline, pill), breadcrumb, pagination; modal, tooltip, dropdown menu; table (header, striped rows, hover, status badges, icon action buttons).
6. **UI states**: skeleton (text, avatar, card, table row); empty state (icon, title, description, primary button); connection error.
7. **Layout, spacing, motion**: spacing 4/8/12/16/24/32/48/64; breakpoints sm 640, md 768, lg 1024, xl 1280 and container; control heights; durations fast 150, base 250, slow 350ms and easing.
8. **General rules**: language, date/number/currency formats, icons, interaction, dangerous actions, data states, accessibility, sample data.

The sample `templates/_gen/frag/system-design.html` already has all 8 blocks with neutral values; replace the tokens in `frame.html` per theme or product, never drop a block. Blocks not applicable to the product (e.g. no avatars) stay, marked "không dùng" in a comment, never deleted.

## Interaction

The screen must be clickable like real components: dialogs, toasts, delete confirmation, table action buttons have behavior in `actions.py` (key `"system-design"`); tabs, pagination, menus, tag removal, loading buttons run via script in the source; state-illustration-only buttons use `data-proto="skip"`. If the project has its own `actions.py` (the sample must not be copied over it), add the `"system-design"` key there.

## Rules

1. **New set** (or set without this screen): build `system-design` **before** other screens, fill in the real tokens of the theme/frame in use, declare it in `canvas.json`.
2. **Old set with a `blank` screen** (the name before 3.1.0): ask whether to merge it into `system-design`. If yes, move `blank`'s content (general rules, tokens) into `system-design`, update the `canvas.json` entry, remove `blank` from sources; if no, keep `blank` and still create `system-design`. In automated runs, create `system-design`, keep `blank`, report it.
3. **Sync dev documentation**: `docs/specs/ui-ux.md` (create the folder if missing) has the same content in Markdown, plus a token table with real values. If screens carry `<!--traces: ...-->`, add a `## Truy vết màn ↔ UC/AC` section: table `Màn | File đầu ra | UC | AC`, one row per screen, rebuilt from every source's `traces` line whenever screens are added, changed or removed. Add one line linking that file into the project's `CLAUDE.md`. If `CLAUDE.md` does not exist, ask before creating it; if it exists, only **add** the link line. Write the document in the project's documentation language (default Vietnamese).
4. **Theme or token changes update all three places** in the same turn: `frame.html` (tokens), the `system-design` screen (if tokens are added/removed), `docs/specs/ui-ux.md`. Approximate tokens are marked "xấp xỉ" in the screen comment and in the document.
5. The screen is a design document, not part of the client's product: explanatory text is allowed (`check.py` skips this screen in the clean-UI scan). With `--publish`, if the user does not want clients to see it, ask once whether to put it on the canvas.
6. Check before delivery: responsive down to 375px without horizontal overflow, dark mode switches tokens correctly, every interaction above works.
