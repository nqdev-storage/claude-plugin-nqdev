# Themes

Load with `--themes` or when changing theme. Tokens go into `_gen/frame.html`; for the System Design screen see `references/system-design.md`.

## `--themes=<name_theme>` mode

Design per a theme/design system's standards and **remember the theme for the whole prototype set**, so later designs stay consistent.

Syntax: `--themes=<name>`. Names with spaces go in quotes (`--themes="material v3"`). `--theme=` is accepted as an alias. Names are normalized: lowercase, spaces/underscores become `-` (`material v3` → `material-v3`).

### Known themes

| Name | Official docs | Notes |
|---|---|---|
| `heroui` | https://heroui.com/ | HeroUI v2 and below (read the docs section for that version) |
| `heroui-v3` | https://heroui.com/ | HeroUI v3 (read the v3 docs section) |
| `bootstrap` | https://getbootstrap.com/ | Bootstrap (the project's version if known, else current docs) |
| `material-v3` | https://m3.material.io/ | Material Design 3 |
| `animate-ui` | https://animate-ui.com/docs | Motion layer (v2.4 per the docs page, read 2026-10-30), no color tokens. See "Overlay themes" |
| `lucianux-uiprompt` | https://lucianlabs.dev/en/uxui-prompt/ | UI element and animation library (not a design system), no hex tokens. See "Overlay themes" |
| `glass-liquid-ios` | https://developer.apple.com/design/human-interface-guidelines/materials | iOS-style Liquid Glass (Apple HIG, Materials). Base theme, **approximate** tokens. See "Theme `glass-liquid-ios`" |

To add a known theme: add a row to this table. Aliases `glass liquid ios`, `liquid-glass` normalize to `glass-liquid-ios`.

### Overlay themes (`animate-ui`, `lucianux-uiprompt`)

These two themes **publish no color, type or radius tokens** (docs read 2026-10-30). Never invent values: treat them as overlay themes.

- Write `.theme.json` with `"kind": "overlay"` and `"approximate": true`. Do not fill `tokens`, `radii`, `weights`, so `lint_theme.py` does not flag color drift.
- Colors, type, radii, spacing: keep the tokens already in `frame.html` (or the saved base theme). With no saved theme, use the skill's default tokens and say so in the summary. An overlay theme **does not replace** the base theme, so when the set already has a base theme, an overlay `--themes=` only adds rules and does not ask to switch the whole set. [cần xác nhận với user nếu muốn hành vi khác]
- File header comment: `<!-- Theme: <name> (<docs>) - overlay -->`.

**`animate-ui`** (animations for shadcn/ui primitives; stack React, Motion, Radix/Base UI/React Aria): apply the docs' **motion rules** to the `--motion-*` tokens and the System Design screen (Layout/Spacing/Motion block):
- springs or short tweens with strong ease-out; exits faster than entrances;
- animate only `transform` and `opacity`, never layout properties; interruptible midway;
- keyboard navigation does not animate;
- respect `prefers-reduced-motion` (disable or reduce motion).
The prototype is plain HTML/CSS, so emulate with CSS transitions, never embed the library. Note the real component names (`@animate-ui/react`) in source comments for handover.

**`lucianux-uiprompt`** (400 elements: 200 components, 200 animations; skill named `lucian-uxui`):
- style scope via `.ux` and the `.uNNN` prefix; colors via `--ux-*` variables wired to the project's theme variables (when embedding library elements);
- demos replay when scrolled into view; interaction or keyboard focus pauses them, and after release they restart from the beginning.
To use a specific element, the user names it or gives its number; the skill reads it from the source page, never from memory.

### Theme `glass-liquid-ios`

A **base** theme (replaces the set's colors, surfaces, radii, shadows), not an overlay. Apple HIG publishes no fixed hex values (search results read 2026-12-04, the full Materials page not yet read), so every value below is **approximate**: write `"approximate": true` in `.theme.json`, write "xấp xỉ" in source comments and the System Design screen, and **tell the user the product owner must confirm**. On first use, re-read Apple's Materials page; if it differs from this table, follow Apple.

Standards (per HIG):
- Glass is only for control/navigation layers floating above content (tab bars, toolbars, sheets, floating buttons), never covering all content. Use sparingly.
- Clear glass only over image-rich backgrounds; consider a dimming layer behind it for legibility. Thicker materials give better contrast for small text.
- Text/icons on glass use strong vibrancy colors; never the faintest text level (quaternary) on thin glass.

Approximate values for `:root` (put into `frame.html` tokens):

| Token | Approximate value | Notes |
|---|---|---|
| `--glass-bg` | `rgba(255,255,255,.55)` (dark: `rgba(28,28,30,.55)`) | glass surface |
| `--glass-blur` | `blur(24px) saturate(180%)` | for `backdrop-filter` and `-webkit-backdrop-filter` |
| `--glass-border` | `1px solid rgba(255,255,255,.35)` | thin light border |
| `--glass-shadow` | `0 8px 32px rgba(0,0,0,.12)` | soft shadow, no colored shadow |
| `--radius-glass` | 20px (small buttons: 999px) | large radius |
| `--font-sans` | `-apple-system, "SF Pro Text", system-ui, sans-serif` | never embed Apple fonts |
| `--accent` | `#007AFF` (dark: `#0A84FF`) | iOS system accent |

Application rules:
- The page background needs an image or a subtle gradient for the glass to blur; on a flat background glass has no effect.
- Fallback: `@supports not (backdrop-filter: blur(1px))` sets a solid `--glass-bg` (alpha ≥ .92). Respect `prefers-reduced-transparency` and `prefers-contrast: more` with the same solid fallback and stronger borders.
- Text on glass meets AA contrast (4.5:1 for body text); if not, raise the glass background alpha, never switch text to light gray.
- Short motion, only `transform` and `opacity`, respect `prefers-reduced-motion`.
- The (i) button tooltip is a floating layer, so it uses glass: `background: var(--glass-bg); backdrop-filter: var(--glass-blur); border: var(--glass-border); color: var(--text)`; solid fallback without `backdrop-filter`; keep 4.5:1 text contrast.
- `lint_theme.py` flags drift only when `.theme.json` has `tokens`/`radii`; for this theme fill `tokens` only for solid colors (`--accent`), never the glass `rgba` values.
- File header comment: `<!-- Theme: glass-liquid-ios (https://developer.apple.com/design/human-interface-guidelines/materials) - xấp xỉ -->`.

### Where it is remembered

`docs/prototype/.theme.json`: **one file for the whole prototype set** (not per design):

```json
{ "theme": "material-v3", "docs": "https://m3.material.io/", "saved": "YYYY-MM-DD" }
```

### Resolving the theme (after `--help`, before designing)

| Situation | Behavior |
|---|---|
| `--themes` given, set has no saved theme | Use it and write it to `.theme.json` |
| `--themes` given, same as saved theme | Use normally |
| `--themes` given, **different** from saved theme | **Ask the user** (see below) |
| No `--themes`, theme saved | Use the saved theme automatically, mention it in the summary |
| No `--themes`, no saved theme | No theme, free style |
| Name not in the known themes table | Ask the user: pick a known theme, or give an official docs link to use a new theme (the link is written to `.theme.json`). Never guess standards from the name |

**When `--themes` differs from the saved theme**, ask (with `AskUserQuestion` if available, otherwise one question; question and options in Vietnamese):
> Bộ prototype này đang dùng theme `<X>`, bạn vừa truyền `<Y>`. Bỏ qua `<Y>` và design tiếp theo theme `<X>` đã biết?
- **[A] Có, bỏ qua `<Y>`, dùng `<X>`** (recommended, keeps the set consistent)
- **[B] Không, dùng `<Y>`**: **switch the whole set's theme** to `<Y>`: overwrite `.theme.json` and re-theme every source, not just new screens (see "Switching the whole set's theme"). State this in the question so the user knows old screens change too.

Cannot ask (automated run) → choose [A].

### Switching the whole set's theme

Runs when the user picks [B] above (or asks to change the set's theme). Re-theme **every** existing source, not just new screens:

1. Scope: `_gen/frame*.html`, `_gen/pane-*`, `_gen/orig/*`, `_gen/frag/*` (including `system-design.html`), and the project's token files if any (`design/tailwind.config.js`, `input.css`, `to_design.py`), `project/canvas.json`, `.theme.json`. Edit the files that exist, skip the rest; never create new token files beyond existing ones.
2. Read the new theme's official docs for tokens (see "Applying theme standards"). If the docs publish no hex (404 or absent), use **approximate tokens**: write `"approximate": true` in `.theme.json`, write "xấp xỉ" in source comments, the `system-design` screen and `docs/specs/ui-ux.md`, and **tell the user the product owner must confirm**.
3. Rebuild: `python3 docs/prototype/_gen/interact.py --all --strict` must be clean.
4. **Scan for theme drift and fix it all** with `python3 docs/prototype/_gen/lint_theme.py` (plus the project's token file paths if any), and re-read by eye:
   - gradients, colored shadows, arbitrary radii, off-standard font weights, off-token colors;
   - button and input sizes per theme (e.g. HeroUI: 40px high, 12px radius);
   - hover, press, focus per theme.
   Bulk color changes must consider background context (see "Rules for working with the real repo").
5. Update tokens in `frame.html`, the `system-design` screen and `docs/specs/ui-ux.md` to the new tokens; summarize: number of screens changed, approximate tokens.

### Applying theme standards

1. Read the **official docs** (`WebFetch`/`WebSearch`) for tokens and standards of the right version. Never rely on memory for concrete values (colors, radii, font sizes). If unreachable, say so, use general knowledge and mark values as approximate.
2. Follow: palette and semantic colors, typography, spacing/grid, radii and elevation, component conventions (buttons, inputs, tables, modals, navigation), theme dark mode, states (hover/focus/disabled), accessibility.
3. Implementation: put tokens into CSS variables in `:root`. Plain CSS libraries (e.g. Bootstrap) may load from allowed CDNs; frameworks needing a build (HeroUI, MUI...) are emulated in HTML/CSS per tokens, never embedded.
4. File header comment: `<!-- Theme: <name> (<docs>) -->`.
5. The "clean UI" rule still applies.

**With `--revert-design`:** the original UI remains the source of truth. `--themes` in this mode declares the original UI's theme (to emulate it correctly and remember it). If not given, the skill detects the UI library in use (from `package.json`, `*.csproj`...) and suggests in the summary ("UI đang dùng X, chạy lại với `--themes=X` để ghi nhớ"), **never saving it on its own**.
