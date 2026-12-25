# Token của theme `colorlib-adminator`

Trích từ CSS của template admin gốc ngày 2026-12-24. CSS gốc đã minify (một dòng), nên cột **Nguồn** ghi `file › selector` thay cho số dòng: `style.css` là CSS dùng chung, `customizer.js` là script đổi màu nhấn. Skill không cần các file đó để chạy, mọi giá trị đã có trong [../assets/tokens.css](../assets/tokens.css).

Màu, bóng, font, mật độ đều **đo từ CSS thật**. Những biến có tên do skill đặt (giá trị vẫn lấy từ CSS gốc) được ghi "(skill đặt tên)".

## Chế độ sáng / tối

Template gốc đổi chế độ bằng thuộc tính `data-theme="light|dark"` trên `<html>` (mặc định `light`). Cùng tên biến, khác giá trị. Prototype giữ đúng cơ chế này: đặt `data-theme` trên `<html>`, công tắc đổi chế độ chỉ đổi thuộc tính, không đổi class component.

## Màu (nguồn: style.css › `:root[data-theme=light]` / `:root[data-theme=dark]`)

| Token | Sáng | Tối | Dùng cho |
|---|---|---|---|
| `--bg-body` | `#f0f4f8` | `#0b1120` | Nền trang |
| `--bg-card` | `#fff` | `#141b2d` | Nền card, ô nhập, menu thả |
| `--bg-sidebar` | `#fff` | `#141b2d` | Nền sidebar |
| `--bg-hover` | `#f8fafc` | `#1c2438` | Hover dòng bảng, mục menu |
| `--bg-muted` | `#f1f5f9` | `#1a2237` | Nền phụ: badge xám, track switch/progress, ô disabled, alert mặc định |
| `--t-base` | `#1e293b` | `#f1f5f9` | Chữ chính, tiêu đề |
| `--t-muted` | `#52637a` | `#b1bfd2` | Chữ phụ, mục nav chưa chọn |
| `--t-light` | `#5f6f84` | `#93a4bd` | Chữ nhạt nhất: eyebrow, header bảng, placeholder |
| `--t-inverse` | `#fff` | `#0b1120` | Chữ trên nền `--primary` |
| `--button-on-bright` | `#0b1120` | = `--t-inverse` | Chữ trên nút success/danger/warning/info |
| `--border` | `#e4e8ef` | `#222c42` | Viền card, ô nhập, sidebar, topbar |
| `--border-soft` | `#eef1f5` | `#1a2237` | Viền trong: kẻ dòng bảng, chân card, divider |
| `--primary` | `#2563eb` | `#60a5fa` | Màu chính (đổi được, xem "Màu nhấn") |
| `--primary-light` | `#3b82f6` | `#93c5fd` | Điểm cuối gradient, biến thể sáng |
| `--primary-dark` | `#1d4ed8` | `#3b82f6` | Hover nút chính, hover link |
| `--primary-soft` | `#eff6ff` | `#0f2847` | Nền mục nav đang chọn, vòng focus ô nhập, badge primary |
| `--primary-ring` | `rgba(37,99,235,.18)` | `rgba(96,165,250,.24)` | Bóng nhẹ dưới nút chính |
| `--success` / `-soft` | `#10b981` / `#ecfdf5` | `#34d399` / `#0f2a20` | Thành công, số tăng |
| `--warning` / `-soft` | `#f59e0b` / `#fffbeb` | `#fbbf24` / `#2b1f08` | Cảnh báo |
| `--danger` / `-soft` | `#ef4444` / `#fef2f2` | `#f87171` / `#2b1414` | Lỗi, xoá, số giảm, dấu bắt buộc |
| `--info` / `-soft` | `#0ea5e9` / `#f0f9ff` | `#38bdf8` / `#0d2232` | Thông tin |
| `--purple` / `-soft` | `#8b5cf6` / `#f5f3ff` | `#a78bfa` / `#1e1a2c` | Màu phụ: chart, tag, gradient avatar |
| `--pink` / `-soft` | `#ec4899` / `#fdf2f8` | `#f472b6` / `#2a1424` | Màu phụ: chart |
| `--teal` / `-soft` | `#14b8a6` / `#f0fdfa` | `#2dd4bf` / `#0e2826` | Màu phụ: chart |
| `--orange` / `-soft` | `#f97316` / `#fff7ed` | `#fb923c` / `#2a1810` | Màu phụ: chart, tag |
| `--overlay` | `rgba(240,244,248,.72)` | `rgba(11,17,32,.72)` | Nền topbar kính (kèm blur) |

Khối mã (nguồn style.css › `:root`, giống nhau ở cả hai chế độ): `--code-bg:#10192c`, `--code-text:#e4ecfc`, `--code-key:#9dc5ff`, `--code-string:#89e2c3`, `--code-number:#ffd58b`.

Quy tắc màu:
- Mỗi màu ngữ nghĩa đi theo cặp: chữ/icon dùng màu đậm, nền dùng bản `-soft`. Badge, alert, icon KPI, tag đều theo cặp này.
- Chữ trên nút đặc: nút primary dùng `--t-inverse`, các nút success/danger/warning/info dùng `--button-on-bright`.
- Hover nút ngữ nghĩa: `color-mix(in srgb, <màu> 88%, #fff)`. Chữ nút soft/outline: `color-mix(in srgb, <màu> 50%, var(--t-base))`, riêng primary 75%.
- Vùng chọn chữ: nền `--primary`, chữ `--t-inverse` (style.css › `::selection`).

### Màu nhấn (nguồn: customizer.js › bảng swatch; style.css › `:root[data-accent]`)

Người dùng đổi được `--primary`. Có 8 mẫu dựng sẵn: Blue `#2563EB` (mặc định), Indigo `#4F46E5`, Violet `#7C3AED`, Rose `#E11D48`, Orange `#EA580C`, Green `#15803D`, Teal `#0D9488`, Slate `#475569`. Khi đổi màu nhấn, các biến còn lại tính theo `--primary`:
- `--primary-light: color-mix(in srgb, var(--primary), #fff 22%)`
- `--primary-dark: color-mix(in srgb, var(--primary), #000 15%)` (chế độ tối: `#000 10%`)
- `--primary-soft: color-mix(in srgb, var(--primary) 8%, var(--bg-card))` (chế độ tối: `14%`)
- `--primary-ring: color-mix(in srgb, var(--primary) 25%, transparent)`

Prototype mặc định dùng Blue. Chỉ đổi màu nhấn khi người dùng yêu cầu. Bản chế độ tối của màu nhấn tự chọn thì là **xấp xỉ** (template gốc tính `--accent-night` trong JS).

### Kiểu sidebar (nguồn: style.css › `:root[data-sidebar=…] .d-sidebar`)

- `tinted`: nền `color-mix(in srgb, var(--primary) 6%, var(--bg-card))`.
- `ink`: sidebar luôn tối dù trang sáng (nền `#0b1120`, viền `#2e3a51`, chữ theo bảng tối).

## Chữ (nguồn: style.css › `:root`, `body`, `.eyebrow`, `.hero-title`, `.card-title`, `.kpi-value`)

| Token | Giá trị |
|---|---|
| `--font-body` | `"Inter", system-ui, …, sans-serif` |
| `--font-display` | `"Inter Tight", "Inter", sans-serif` dùng cho tiêu đề trang, tiêu đề card, số KPI, tiêu đề modal |
| `--font-mono` (skill đặt tên) | `"JetBrains Mono", ui-monospace, monospace` dùng cho eyebrow, nhãn nav, header bảng, phím tắt, giờ, email |

Font được nạp từ Google Fonts: `Inter` 400/500/600/700, `Inter Tight` 500/600/700, `JetBrains Mono` 400/500 (style gốc: `index.html` › `<link>`). Skill không kèm file font.

| Vai trò | Cỡ / weight / line-height / letter-spacing |
|---|---|
| Body | 14px / 400 / 1.55 / `-.003em`, `font-feature-settings:"cv11","ss01","ss03"` |
| Tiêu đề trang (`.hero-title`) | `clamp(28px,3.2vw,36px)` / 700 / 1.15 / `-.028em`, display |
| Tiêu đề trang nhỏ | `clamp(24px,2.4vw,28px)` |
| Số KPI | 44px / 700 / 1 / `-.035em`, display; đơn vị `sup` 17px |
| Tiêu đề card | 16px / 700 / `-.02em`, display |
| Tiêu đề modal | 15px / 700 / `-.012em`, display |
| Chữ UI (nav, bảng, ô nhập, nút) | 13px / 500–600 |
| Chữ phụ | 12–12.5px; help/error 11.5px |
| Eyebrow | 10px / 500 / `.18em`, VIẾT HOA, mono, `--t-light` |
| Header bảng, nhãn nav | 10px / `.14em`–`.2em`, VIẾT HOA, mono |
| Badge, tag | 10.5px / 600 / `.02em` |

- Weight được dùng (đếm trong style.css): 600 ×40, 500 ×21, 700 ×15, 400 ×1. Chỉ dùng 400/500/600/700.
- Cỡ chữ dày đặc ở 10–13px: đây là UI admin mật độ cao, không phóng to chữ thân.

## Bố cục (nguồn: style.css › `.shell`, `.main`, `.d-topbar`, `.content`, `.grid`)

| Token | Giá trị |
|---|---|
| `--sidebar-w` (skill đặt tên) | `248px` (`.shell` lưới `248px minmax(0,1fr)`) |
| `--sidebar-w-rail` (skill đặt tên) | `72px`, sidebar thu thành rail ở 720–1100px |
| `--topbar-h` (skill đặt tên) | `60px` |
| `--page-gutter` | `32px` (≤720px: `16px`) |

- Nội dung: `padding: 32px var(--page-gutter) 24px`. Lưới 12 cột, gap `--panel-gap`; hàng KPI 4 cột.
- Form: lưới 2 cột, gap `18px 22px`; ≤720px còn 1 cột.
- Breakpoint: **1100px** (sidebar thành rail 72px), **880px** (rút gọn breadcrumb), **720px** (sidebar thành ngăn kéo, gutter 16px), phụ 600/480/380px.

### Mật độ (nguồn: style.css › `:root[data-density=…]` và fallback trong `var()`)

| Biến | Compact | Mặc định | Relaxed |
|---|---|---|---|
| `--panel-padding` | 14px | 22px | `clamp(20px,2vw,30px)` |
| `--panel-gap` | 12px | 20px | 26px |
| `--row-padding` | 7px | 11px | 16px |
| `--nav-padding` | 6px | 9px | 13px |
| `--section-gap` | 14px | 22px | 30px |

## Bo góc + bóng

| Token | Giá trị | Dùng cho |
|---|---|---|
| `--r-xs` | 4px | Phím tắt `.kbd`, thanh cuộn |
| `--r-sm` | 6px | Mục submenu, icon alert |
| `--r-md` | 8px | Nút, ô nhập, mục nav, icon button, ô tìm kiếm |
| `--r-lg` | 10px | Alert, submenu nổi |
| `--r-xl` | 12px | Menu thả |
| `--r-card` | 14px | Card, KPI card, modal |
| `--r-pill` | 999px | Badge, tag, switch, progress |
| — | 9px / 7px | Tab dạng pill (khung 9px, mục 7px), icon KPI 9px |
| — | 50% | Avatar, chấm |

(Tên `--r-*` do skill đặt; giá trị đếm từ style.css: 8px ×11, 999px ×9, 6px ×8, 4px ×6, 14px ×5.)

| Bóng | Sáng | Tối | Dùng cho |
|---|---|---|---|
| `--shadow-sm` | `0 1px 2px 0 rgba(15,23,42,.04)` | `rgba(0,0,0,.4)` | Avatar, tab pill đang chọn, hover nút ghost |
| `--shadow-card` | `0 1px 3px 0 rgba(15,23,42,.06), 0 1px 2px -1px rgba(15,23,42,.04)` | `…rgba(0,0,0,.3)…` | Card |
| `--shadow-lg` | `0 10px 15px -3px rgba(15,23,42,.08), 0 4px 6px -4px rgba(15,23,42,.05)` | `…rgba(0,0,0,.5)…` | Menu thả, modal |

## Chuyển động (nguồn: style.css › `transition`, `@keyframes`)

| Token | Giá trị | Dùng cho |
|---|---|---|
| `--ease` (skill đặt tên) | `cubic-bezier(.2,.7,.2,1)` | Hiện nội dung, switch, progress |
| `--ease-std` (skill đặt tên) | `cubic-bezier(.4,0,.2,1)` | Mở submenu |

- Đổi màu/nền/viền: `.15s`–`.18s ease`. Transform: `.2s`–`.24s`. Submenu: `.28s`.
- Hiện khi vào trang: `rise-in` (`opacity 0→1`, `translateY(10px→0)`, `.6s var(--ease)`) cho hero, lưới, KPI. Progress: `bar-in` (`scaleX 0→1`, `.9s`). Spinner `.7s linear` lặp.
- `prefers-reduced-motion: reduce` → tắt mọi animation/transition (style.css › `@media(prefers-reduced-motion:reduce)`).
- Focus-visible: `outline: 2px solid var(--primary); outline-offset: 2px`. Ô nhập focus thì dùng vòng `box-shadow: 0 0 0 3px var(--primary-soft)` thay cho outline.

## Ngoại lệ so với kiểm tra drift của `/nqdev:nqdev-design-to-artifact`

`lint_theme.py` có thể báo những chỗ sau. Đây là chủ ý của theme, giữ nguyên:
- **Gradient avatar**: `linear-gradient(135deg, var(--primary), var(--purple))`. Các cặp khác: success→teal, danger→warning, info→primary-light, orange→pink, purple→pink. Thêm progress `.gradient` (primary→purple, 90deg).
- **Bóng `rgba(15,23,42,…)`** trong `--shadow-*` của chế độ sáng: bóng trung tính ám xanh slate, không phải màu mới.
- **`--primary-ring`** dưới nút chính: `0 1px 2px var(--primary-ring)`.
- **Topbar kính**: nền `--overlay` + `backdrop-filter: saturate(140%) blur(10px)`; nền ngăn kéo `rgba(15,23,42,.5)` + `blur(2px)`.
- `#fff` viết tắt (núm switch, chữ trên avatar/badge đặc) đã có trong `theme.json` (`white-short`).
