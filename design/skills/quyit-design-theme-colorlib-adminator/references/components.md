# Component của theme `colorlib-adminator`

Thông số đo từ CSS của template gốc. Nguồn ghi là `style.css › selector`, chỉ để truy gốc. Token xem [tokens.md](tokens.md). Prototype được đặt tên class khác, miễn giữ đúng thông số. Mọi màu đều qua biến, nên component tự đổi theo `data-theme`.

## Khung trang (`.shell`, `.d-sidebar`, `.d-topbar`, `.content`)

- Lưới: sidebar `248px` + nội dung `minmax(0,1fr)`, cao tối thiểu 100vh.
- **Sidebar**: nền `--bg-sidebar`, viền phải 1px `--border`, `position:sticky; height:100vh`, đệm `22px 16px 18px`, các nhóm cách nhau `--section-gap`. Trên cùng là logo, dưới cùng là khối workspace (avatar 32px gradient, tên 13px/600, vai trò 11px `--t-light`) ngăn bằng viền trên `--border-soft`.
- **Nhãn nhóm nav**: 10px mono, VIẾT HOA, `letter-spacing:.2em`, `--t-light`, đệm `0 10px 6px`.
- **Mục nav**: flex, gap 12px, đệm `var(--nav-padding) 12px`, bo 8px, chữ 13px/500 `--t-muted`, icon nét 17px (stroke 1.75).
  - Hover: nền `--bg-hover`, chữ `--t-base`.
  - Đang chọn: nền `--primary-soft`, chữ `--primary`, vạch trái `box-shadow: inset 3px 0 0 var(--primary)`.
  - Badge của nav: viên thuốc 9px/700; `pro` nền `--primary`, `hot` cặp danger, `new` cặp success.
- **Submenu**: thụt 20px, có đường dọc 1px `--border` bên trái. Mục con 12.5px, bo 6px; hover dịch chữ thêm 3px. Mở bằng `max-height`, `.28s var(--ease-std)`; chevron xoay 90°.
- **Topbar**: cao 60px, sticky, nền `--overlay` + `blur(10px)`, viền dưới `--border`, đệm ngang `--page-gutter`. Bên trái là breadcrumb (13px/500 `--t-muted`, mục hiện tại `--t-base`/600). Bên phải theo thứ tự: ô lệnh, icon button, avatar.
  - **Ô lệnh/tìm kiếm** (`.cmd`): rộng ≥220px, đệm `7px 10px`, bo 8px, viền `--border`, chữ `--t-light`, có phím tắt `.kbd` (mono 10px, nền `--bg-muted`, bo 4px). Hover: viền `--primary` + vòng 3px `--primary-soft`.
  - **Icon button**: 36×36, bo 8px, icon 17px `--t-muted`; hover nền `--bg-hover`. Số đếm: viên thuốc 16px, chữ 9.5px/600, viền 2px `--bg-body`, nền danger hoặc info.
  - **Avatar**: 34px tròn, gradient primary→purple, viền 2px `--bg-card`, chữ 13px/600 trắng.
- **Nội dung**: đệm `32px var(--page-gutter) 24px`. **Footer**: 12px `--t-muted`, link `--primary`/600, phần meta mono 10.5px.
- **Responsive**: 720–1100px sidebar thu thành rail 72px (submenu nổi thành popover bo 10px, `--shadow-lg`). ≤720px sidebar thành ngăn kéo trượt, có nút hamburger 36px, nền phủ `rgba(15,23,42,.5)` + blur 2px.

## Tiêu đề trang (`.hero`)

Flex, căn đáy, `justify-content: space-between`, cách nội dung 28px, hiện dần `rise-in`. Bên trái: eyebrow (cách 10px), tiêu đề display `clamp(28px,3.2vw,36px)`/700 (cụm nhấn trong tiêu đề màu `--primary`), mô tả 14px/1.6 `--t-muted`, rộng tối đa 60ch. Bên phải: hàng nút gap 8px (ghost + primary).

## Card (`.card`)

- Nền `--bg-card`, viền 1px `--border`, bo **14px**, bóng `--shadow-card`, đệm `--panel-padding`.
- **Đầu card**: flex căn đáy, viền dưới `--border-soft`, đệm dưới 16px, cách thân 20px. Gồm eyebrow (cách 4px) và tiêu đề display 16px/700. Bên phải là link hành động 12px/600 `--primary` (hover `--primary-dark`) kèm mũi tên 12px.
- Lưới card: 12 cột, gap `--panel-gap`; card thường chiếm 6 hoặc 12 cột.

## KPI card (`.kpi-card`)

- Hàng 4 cột, gap `--panel-gap`, cách nội dung 20px. Card cùng khung với `.card`, flex dọc, gap 14px.
- Đầu card: icon 32px bo 9px theo cặp màu (nền `-soft`, icon màu đậm, nét 15px) và nhãn 13px/500 `--t-muted`.
- Số: display 44px/700, `letter-spacing:-.035em`, line-height 1; đơn vị viết dạng `sup` 17px `--t-muted`.
- So sánh: viền trên **nét đứt** 1px `--border-soft`, đệm trên 12px, chữ 12px; con số mono 11.5px/600; số tăng `--success`, số giảm `--danger`, kèm mũi tên 11px.

## Nút (`.btn`)

| Thuộc tính | Giá trị |
|---|---|
| Khung | inline-flex, gap 8px, đệm `9px 14px`, bo 8px, viền 1px trong suốt, không xuống dòng |
| Chữ | 13px / 600 |
| Icon | 14px, stroke 2 |
| Cỡ | `--lg` đệm `12px 18px`, chữ 14px; `--sm` đệm `6px 10px`, chữ 11.5px; nút chỉ có icon đệm 9px (sm 6, lg 12) |
| Transition | `all .18s ease` |
| Disabled | `opacity:.6; cursor:not-allowed`; đang chạy (`aria-busy`) giữ opacity 1, kèm spinner |

Biến thể:
- **Primary**: nền `--primary`, chữ `--t-inverse`, bóng `0 1px 2px var(--primary-ring)`. Hover: nền `--primary-dark`.
- **Ghost**: nền `--bg-card`, viền `--border`, chữ `--t-base`. Hover: viền `--t-light` + `--shadow-sm`.
- **Secondary**: nền `--bg-muted`, viền `--border`. Hover: nền `--bg-hover`, viền `--t-light`.
- **Success / Danger / Warning / Info** (đặc): nền màu đó, chữ `--button-on-bright`. Hover: `color-mix(…88%, #fff)`.
- **Soft**: nền `-soft`, chữ `color-mix(màu 50%, --t-base)` (primary 75%).
- **Outline**: nền trong, viền màu đó. Hover: nền `-soft`.
- **Nhóm nút**: bo 8px, khung `box-shadow: 0 0 0 1px var(--border)`, các nút ngăn bằng viền 1px. Nút đang chọn: nền `--primary-soft`, chữ `--primary`.

## Ô nhập (`.input`, `.select`, `.textarea`, `.field`)

| Trạng thái | Giá trị |
|---|---|
| Mặc định | nền `--bg-card`, viền 1px `--border`, bo 8px, đệm `9px 12px`, chữ 13px `--t-base`; placeholder `--t-light` |
| Focus | viền `--primary` + vòng `0 0 0 3px var(--primary-soft)` |
| Disabled | nền `--bg-muted`, chữ `--t-light`, `not-allowed` |
| Lỗi (`.is-invalid`) | viền `--danger`; khi focus vòng `--danger-soft` |

- Field: flex dọc, gap 6px. Nhãn 12px/600 `--t-base`, dấu bắt buộc `--danger`. Help 11.5px `--t-muted`. Lỗi 11.5px `--danger` kèm icon.
- Hàng hành động của form: viền trên `--border-soft`, cách 18px, gap 10px; có spacer đẩy nút chính sang phải.
- **Switch**: track 34×20 viên thuốc, nền `--bg-muted`, viền `--border`; núm trắng 14px, bóng `0 1px 3px rgba(0,0,0,.2)`. Bật: track `--primary`, núm trượt 14px, `.2s var(--ease)`.

## Bảng (`.table`)

- Rộng 100%, `border-collapse`. Bọc `overflow-x:auto` trên màn nhỏ.
- Header: mono 10px/500, `letter-spacing:.14em`, VIẾT HOA, `--t-light`, đệm `10px 0 12px`, viền dưới `--border`.
- Ô: 13px, đệm `var(--row-padding) 0`, viền dưới `--border-soft` (dòng cuối không viền). Hover dòng: nền `--bg-hover`, `.16s`.
- Cột tên `--t-base`/600; cột ngày 12px `--t-muted`; cột tiền 600 căn phải, dương `--success`, âm `--danger`.
- Trạng thái trong bảng dùng tag (viên thuốc 10.5px/600, đệm `3px 9px`, theo cặp màu).

## Badge (`.badge`) và tag (`.tag`)

Viên thuốc, đệm `3px 8px`, chữ 10.5px/600, `letter-spacing:.02em`. Mặc định nền `--bg-muted`, chữ `--t-muted`. Biến thể primary/success/danger/warning/info/purple theo cặp `-soft`/màu đậm. `solid`: nền `--primary`, chữ trắng. `dot`: chấm 6px màu `currentColor` đứng trước chữ.

## Alert (`.alert`)

Lưới `24px 1fr auto`, gap 12px, đệm `14px 16px`, bo 10px, chữ 13px/1.5. Viền trái 3px. Mặc định nền `--bg-muted`, viền `--t-muted`. Biến thể success/danger/warning/info/primary: nền `-soft`, viền trái màu đậm, ô icon 20px bo 6px (nền `color-mix(in oklab, màu 14%, transparent)`). Tiêu đề 600. Nút đóng 22px bo 5px, hover nền `--bg-hover`.

## Tab (`.tabs`)

- Gạch chân: hàng có viền dưới `--border`, gap 4px. Mục: đệm `10px 14px`, 13px/500 `--t-muted`, viền dưới 2px trong suốt. Đang chọn: viền `--primary`, chữ `--primary`/600.
- Pill: khung nền `--bg-muted`, bo 9px, đệm 3px. Mục: bo 7px, 12.5px, đệm `7px 12px`. Đang chọn: nền `--bg-card` + `--shadow-sm`.

## Menu thả (`.dd-menu`) và modal

- **Menu thả**: nền `--bg-card`, viền `--border`, bo 12px, bóng `--shadow-lg`, rộng tối thiểu 340px (menu hồ sơ 220–320px). Hiện bằng opacity + translateY. Đầu menu 12.5px/600, đệm `14px 18px`. Mục đệm `10px 18px` (mục thông báo `12px 18px`, avatar 36px), mỗi mục ngăn bằng `--border-soft`, hover `--bg-hover`. Mục nguy hiểm chữ `--danger`, hover nền `--danger-soft`. Chân menu là link 12.5px/600 `--primary`, căn giữa.
- **Modal**: rộng tối đa 480px, nền `--bg-card`, viền `--border`, bo 14px, `--shadow-lg`. Đầu: đệm `16px 20px`, tiêu đề display 15px/700, viền dưới `--border-soft`. Thân: 13.5px/1.6 `--t-muted`, đệm `18px 20px`. Chân: căn phải, gap 8px, đệm `14px 20px`, viền trên `--border-soft`.

## Progress và spinner

- Progress: track viên thuốc cao 8px (`thin` 4px, `tall` 14px), nền `--bg-muted`. Thanh `--primary` (hoặc màu ngữ nghĩa, gradient primary→purple, sọc 45°), chạy `bar-in .9s var(--ease)`.
- Spinner: 22px (sm 14, lg 36), viền 2.5px `--bg-muted`, viền trên `--primary`, `.7s linear` lặp.

## Biểu đồ

Template gốc đọc màu series từ biến CSS lúc chạy, nên chart tự đổi theo sáng/tối và màu nhấn. Thứ tự màu series: `--primary`, `--success`, `--info`, `--warning`, `--danger`, `--purple`, `--pink`, `--orange`, `--teal`. Chữ trục `--t-muted`/`--t-light`, lưới `--border`. Thứ tự series là **xấp xỉ** (template gốc lấy màu theo tên trong từng chart).

## Màn System Design (8 khối của `/nqdev:nqdev-design-to-artifact`)

Giữ đủ 8 khối. Màn này có công tắc sáng/tối (đặt `data-theme` trên `<html>`) để xem token ở cả hai chế độ. Phần template gốc không có thì giữ mẫu của `/nqdev:nqdev-design-to-artifact`, tô bằng token và ghi "xấp xỉ".

| # | Khối | Giá trị theme | Không có ở template gốc |
|---|---|---|---|
| 1 | Màu + token | Bảng 2 cột sáng/tối: nền (`--bg-*`), chữ (`--t-*`), viền, primary + 4 biến thể, 4 màu ngữ nghĩa + 4 màu phụ theo cặp `-soft`; 8 mẫu màu nhấn; bóng sm/card/lg; bo 4/6/8/10/12/14/999 | — |
| 2 | Chữ | Inter (thân), Inter Tight (display), JetBrains Mono (nhãn). Tiêu đề trang 28–36/700, KPI 44/700, tiêu đề card 16/700, body 14/1.55, UI 13, phụ 12, eyebrow 10 mono hoa | H4–H6 riêng (xấp xỉ: 20/18/16, weight 700, display) |
| 3 | Form controls | Mọi biến thể nút + cỡ + disabled/loading, nhóm nút, input/select/textarea (focus, lỗi, disabled), switch | Checkbox/radio (xấp xỉ: 16px, bo 4px, nền `--primary` khi chọn) |
| 4 | Icon + avatar | Icon nét (stroke 1.75–2) cỡ 14/15/17px; avatar 32/34/36px tròn gradient; chấm số đếm | — |
| 5 | Component nền | Card, KPI card, bảng, badge/tag, alert, tab gạch/pill, menu thả, modal, progress, breadcrumb | Toast, phân trang (tô bằng token, bo 8px) |
| 6 | Trạng thái UI | Spinner, nút loading, ô lỗi | Skeleton, empty state (xấp xỉ: nền `--bg-muted`, chữ `--t-light`) |
| 7 | Bố cục, khoảng cách, chuyển động | Sidebar 248 / rail 72, topbar 60, gutter 32/16, lưới 12 cột; mật độ compact/mặc định/relaxed; breakpoint **1100/880/720**; `.15–.18s` màu, `.2–.24s` transform, `rise-in .6s var(--ease)` | Thang 768/1024/1280 của `/nqdev:nqdev-design-to-artifact`: ghi rõ theme dùng 720/880/1100 |
| 8 | Quy tắc chung | Chữ hiển thị trong HTML; tôn trọng `prefers-reduced-motion`; focus `--primary`; RTL dùng thuộc tính logical (`inline-start/end`); brand **hư cấu** (xem SKILL.md) | — |
