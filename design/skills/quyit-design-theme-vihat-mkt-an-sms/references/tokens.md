# Token của theme `vihat-mkt-an-sms`

Trích từ CSS của site marketing gốc ngày 2026-12-24. Cột **Nguồn** chỉ ghi gốc gác (`tên-file.css:dòng` của site gốc), skill không cần file đó để chạy. Giá trị đã có sẵn trong [../assets/tokens.css](../assets/tokens.css).

Mọi giá trị ở đây là **đo từ CSS thật**, không xấp xỉ. Chỗ nào là quy ước suy ra từ tần suất dùng thì ghi "(quy ước)".

## Màu

| Token | Giá trị | Dùng cho | Nguồn |
|---|---|---|---|
| `--muc` | `#101F38` | Nền khối tối, chữ trên vùng chọn | nen.css:6 |
| `--muc-2` | `#17294A` | Nền thẻ tối, cửa sổ mã | nen.css:6 |
| `--vien-toi` | `#27395C` | Viền trên nền tối | nen.css:6 |
| `--chu-toi` | `#EAF0F8` | Chữ trên nền tối | nen.css:6 |
| `--chu-toi-phu` | `#9FB0C8` | Chữ phụ trên nền tối | nen.css:6 |
| `--trang` | `#FFFFFF` | Nền trang, nền thẻ, nền ô nhập | nen.css:7 |
| `--giay` | `#F6F9FC` | Nền khối xen kẽ (`.khoi.giay`), hover nhẹ | nen.css:7 |
| `--vien` | `#E5EDF5` | Viền mặc định (thẻ, ô nhập, header khi cuộn) | nen.css:7 |
| `--chu` | `#061B31` | Chữ chính, tiêu đề | nen.css:7 |
| `--chu-phu` | `#50617A` | Đoạn dẫn, mô tả | nen.css:7 |
| `--chu-nhat` | `#64748D` | Chữ nhạt nhất (phần sau của câu mở mục) | nen.css:7 |
| `--vien-hover` | `#C9D3C6` | Viền ô nhập khi hover (site gốc viết thẳng hex, skill đặt tên token) | 50-bieu-mau.css:64 |
| `--xanh` | `#7EB142` | Màu chính: nút chính, viền nút phụ, viền thẻ khi hover, chấm | nen.css:8 |
| `--xanh-hover` | `#6C9E35` | Hover nút chính | nen.css:8 |
| `--xanh-dam` | `#3C7A1A` | Chữ màu thương hiệu trên nền sáng (nhãn mục, link, nút phụ), viền ô nhập khi focus | nen.css:8 |
| `--xanh-sang` | `#B4E36A` | Chữ màu thương hiệu trên nền tối, nền vùng chọn chữ | nen.css:8 |
| `--xanh-nen` | `#EEF6E6` | Nền huy hiệu xanh, vòng focus ô nhập, hover nút trắng | nen.css:8 |
| `--nuoc` | `#1FAED3` | Viền focus-visible toàn trang, chấm phụ, ánh nền khối tối | nen.css:9 |
| `--do` | `#E5484D` | Lỗi (viền ô nhập `aria-invalid`, dấu sao bắt buộc), chấm đỏ | nen.css:9 |

Quy tắc màu:
- `#fff` viết tắt được phép (bằng `--trang`, có trong `theme.json` dưới khoá `trang-ngan`).
- Chữ xanh trên nền sáng luôn là `--xanh-dam`, không phải `--xanh` (quy ước: `--xanh` chỉ làm nền nút/viền).
- Trên nền tối: tiêu đề `#fff`, đoạn dẫn `--chu-toi-phu`, chữ xanh `--xanh-sang`.
- Khung focus: `outline:2px solid var(--nuoc); outline-offset:2px` (nen.css:42).

## Chữ

| Token | Giá trị | Nguồn |
|---|---|---|
| `--f-td`, `--f-than` | `"Be Vietnam Pro", system-ui, sans-serif` (một họ chữ cho cả tiêu đề và thân) | nen.css:10-11 |
| `--f-ma-that` | `"Geist Mono", ui-monospace, Menlo, monospace`, **chỉ** trong cửa sổ mã | nen.css:13 |
| `--h-lon` | `clamp(36px,3.9vw,56px)`, tiêu đề hero | nen.css:15 |
| `--h1` | `clamp(32px,3.33vw,48px)`, line-height 1.15 | nen.css:15, 36 |
| `--h2` | `clamp(26px,2.25vw,32px)` | nen.css:15 |
| `--h3` | `clamp(22px,1.8vw,26px)` | nen.css:15 |
| `--h4` | `22px`, line-height 1.1 | nen.css:15, 39 |

- Thân: 16px, line-height 1.45 (nen.css:27). Đoạn dẫn mục: 18px / 1.4, màu `--chu-phu`, rộng tối đa 640px (nen.css:64).
- Tiêu đề h1–h4: **weight 400**, letter-spacing `-0.02em`, line-height 1.12 (nen.css:35). Tiêu đề mỏng là nét nhận diện, không làm đậm.
- Weight cho phép: 400, 500, 600 (site nạp đúng ba mức này; đếm trong CSS: 500 ×208, 600 ×116, 400 ×59). 300 và 700 chỉ xuất hiện lẻ (×6, ×1), không dùng.
- Số liệu: `font-variant-numeric:tabular-nums` (nen.css:46).
- Font nạp từ Google Fonts: `Be Vietnam Pro` 400/500/600 và `Geist Mono` 400/500. Skill không kèm file font; máy không có mạng thì rơi về `system-ui`.

## Bố cục

| Token | Giá trị | Nguồn |
|---|---|---|
| `--rong` | `1232px`, chiều rộng nội dung | nen.css:16 |
| `--le` | `33px`, lề ngang khung | nen.css:16 |
| `--cach-khoi` | `clamp(64px,7.5vw,112px)`, đệm trên/dưới mỗi khối | nen.css:16 |
| `--cao-dau` | `72px`, cao header dính | nen.css:19 |

- Khung: `max-width: calc(var(--rong) + 2*var(--le)); padding-inline: var(--le)` (nen.css:49).
- Lưới: `.luoi-2/3/4` gap 24px; ≤900px còn 2 cột, ≤640px còn 1 cột (nen.css:139-144).
- Breakpoint (đếm `@media`): **900px** ×38, **640px** ×34 là hai mốc chính; 1100px ×16 phụ (menu ngang).
- Khoảng cách hay dùng: 8, 12, 16, 24, 32, 40, 48, 64 (quy ước).

## Bo góc + bóng

| Token | Giá trị | Dùng cho | Nguồn |
|---|---|---|---|
| `--bo-nut` | `6px` | Nút, huy hiệu, mục menu | nen.css:17 |
| `--bo-the` | `8px` | Thẻ, ô nhập, cửa sổ mã | nen.css:17 |
| `--bo-tam` | `16px` | Tấm lớn (thẻ gói giá, biểu mẫu) | nen.css:17 |
| `--bong` | `0 8px 24px -8px rgba(6,27,49,.16)` | **Chỉ** thẻ nhỏ trong hình minh hoạ, bảng thả xuống | nen.css:18 |

- Bán kính khác còn gặp: 4px (focus), 10px, 12px, `999px` (viên thuốc), `50%` (tròn).
- Thẻ thường **không bóng**: nền trắng + viền 1px `--vien` (nen.css:110).
- Bóng màu duy nhất được dùng: hover nút chính `0 8px 20px -8px rgba(126,177,66,.6)` (nen.css:87).

## Chuyển động

| Token | Giá trị | Nguồn |
|---|---|---|
| `--em` | `cubic-bezier(.2,.7,.2,1)`, ease-out mạnh, dùng cho mọi transform | nen.css:20 |

- Đổi màu/viền/nền: `.2s` (ô nhập `.15s`). Transform nhỏ (nhích icon, nhấc nút): `.2s var(--em)`. Hiện dần khi cuộn: `.5s`–`.9s var(--em)`.
- Nhích: icon mũi tên `translateX(3px)`, nút `translateY(-1px)` khi hover.
- Chỉ animate `transform`, `opacity`, màu. Mọi chuyển động bọc trong `@media (prefers-reduced-motion:no-preference)`; tắt chuyển động thì giao diện vẫn bấm được đủ.

## Ngoại lệ so với kiểm tra drift của `/nqdev:nqdev-design-to-artifact`

- **Gradient khối tối** là chủ ý của theme (nen.css:52-56), `lint_theme.py` có báo thì bỏ qua đúng chỗ này:
  `radial-gradient(60% 55% at 78% 30%, rgba(126,177,66,.20), transparent 70%), radial-gradient(45% 50% at 8% 100%, rgba(31,174,211,.08), transparent 70%)` trên nền `--muc`.
- **Bóng xanh khi hover nút chính** `0 8px 20px -8px rgba(126,177,66,.6)` (nen.css:87): bóng màu duy nhất của theme.
- **Header kính** khi cuộn: `rgba(255,255,255,.92)` + `backdrop-filter: blur(10px)` (nen.css:196).
- Các `rgba(...)` trên nền tối (vd huy hiệu tối) là biến thể trong suốt của token, không phải màu mới.
