# Component của theme `vihat-mkt-an-sms`

Quy chuẩn đo từ CSS của site gốc (cột nguồn là `tên-file.css:dòng` của site gốc, chỉ để truy gốc). Token xem [tokens.md](tokens.md). Tên class gốc là tiếng Việt không dấu, prototype được đặt tên class khác, miễn giữ đúng thông số.

## Nút (`.nut`), nguồn nen.css:79-98

| Thuộc tính | Giá trị |
|---|---|
| Cao × đệm | 46px × `0 22px`; nhỏ (`.nho`) 40px × `0 18px`, chữ 14px |
| Chữ | 15px, weight 500, line-height 1, không xuống dòng |
| Bo góc | `--bo-nut` (6px), viền 1px |
| Icon | 16px, cách chữ 6px; hover/focus nhích `translateX(3px)` |
| Transition | màu/nền/viền `.2s`, transform `.2s var(--em)` |

Biến thể:
- **Chính** (`.chinh`): nền + viền `--xanh`, chữ `#fff`. Hover/focus: nền + viền `--xanh-hover`, `translateY(-1px)`, bóng `0 8px 20px -8px rgba(126,177,66,.6)`.
- **Phụ** (`.phu`): nền trong, viền `--xanh`, chữ `--xanh-dam` (trên nền tối: chữ `#fff`). Hover/focus: nền `--xanh`, chữ `#fff`, `translateY(-1px)`.
- **Trắng** (`.trang`): nền `#fff`, chữ `--xanh-dam`; ở header có viền `--vien`. Hover/focus: nền `--xanh-nen` (header: viền `--xanh`).
- Hàng nút: flex, gap 12px, xuống dòng được.

## Link mũi tên (`.lk`), nguồn nen.css:100-105

Chữ 16px weight 500 màu `--xanh-dam` (nền tối: `--xanh-sang`), icon 16px. Hover/focus: gạch chân 1px, `text-underline-offset:4px`, icon nhích 3px.

## Thẻ (`.the`), nguồn nen.css:108-114

- Nền `--trang`, viền 1px `--vien`, bo `--bo-the` (8px), **không bóng**, đệm thân 24px.
- Hover/focus-within: viền đổi sang `--xanh`. Transition viền `.2s`, transform `.25s var(--em)`.
- Thẻ tối: nền `--muc-2`, viền `--vien-toi`, chữ `--chu-toi`; hover viền `rgba(180,227,106,.45)`.
- Tấm lớn (thẻ gói giá, khung biểu mẫu): bo `--bo-tam` (16px), nguồn 63-bang-gia.css:15, 50-bieu-mau.css:29.

## Huy hiệu (`.huy`), nguồn nen.css:116-123

Cao 28px, đệm `0 12px`, bo 6px, chữ 13px weight 600; lớn (`.lon`) 34px, chữ 14px weight 500.
- Xanh: nền `--xanh-nen`, chữ `--xanh-dam` (nền tối: nền `rgba(126,177,66,.14)`, chữ `--xanh-sang`).
- Viền: viền `--vien`, chữ `--chu-phu`, nền trong.

## Chấm trạng thái (`.cham`), nguồn nen.css:125-130

Tròn 8px, mặc định `--xanh`; biến thể `--nuoc`, `--do`, `--xanh-sang`. Chấm "sống": vòng lan `scale(1→3.2)`, `opacity .6→0`, `1.8s var(--em)` lặp (chỉ khi cho phép chuyển động).

## Số liệu (`.so`), nguồn nen.css:132-136

Số 40px weight 400, line-height 1.05, letter-spacing `-0.02em`, `tabular-nums`, màu `--chu` (nền tối `#fff`). Nhãn dưới: 15px `--chu-phu`, cách 8px.

## Ô nhập (`.bm-nhap`), nguồn 50-bieu-mau.css:58-72

| Thuộc tính | Giá trị |
|---|---|
| Nhãn | 14px weight 500 `--chu`, cách ô 8px; dấu sao bắt buộc `--do` weight 600 |
| Ô | cao 48px, đệm `0 14px`, chữ 16px, nền `--trang`, viền 1px `--vien`, bo 8px |
| Hover | viền `--vien-hover` (`#C9D3C6`) |
| Focus | viền `--xanh-dam` + vòng `box-shadow:0 0 0 3px var(--xanh-nen)` |
| Lỗi | `aria-invalid="true"` → viền `--do` |
| Textarea | min-height 104px, đệm `12px 14px`, line-height 1.5 |
| Select | đệm phải 40px, mũi tên chevron 16px cách phải 14px; placeholder màu `--chu-phu` |
| Lưới form | 2 cột, gap `20px 16px`; ô rộng hết hàng khi cần |

## Header dính (`#dau-trang`), nguồn nen.css:194-209

- Cao `--cao-dau` (72px), `position:sticky`, nền trong suốt; khi cuộn: nền `rgba(255,255,255,.92)` + `blur(10px)` + viền dưới `--vien`. Transition `.3s`.
- Logo cao 32px trong vùng 44px. Mục menu: cao 40px, bo 6px; hover nền `rgba(6,27,49,.04)` (khi đã cuộn: `--giay`).
- Phải: nút trắng có viền ("Đăng nhập") + nút chính.

## Khối + tiêu đề mục, nguồn nen.css:49-76

- Khối: đệm dọc `--cach-khoi`; xen kẽ nền `--trang` / `--giay` (`.khoi.giay`); khối tối nền `--muc` + gradient (xem tokens.md, Ngoại lệ).
- Nhãn mục (eyebrow): 14px weight 600, màu `--xanh-dam` (nền tối `--xanh-sang`), không viết hoa.
- Cụm tiêu đề: rộng tối đa 720px, cách nội dung `clamp(40px,5vw,64px)`; h2 cách nhãn 16px; đoạn dẫn 18px `--chu-phu`.
- Câu mở mục: cỡ `--h2` weight 400, câu đầu màu `--chu`, phần sau màu `--chu-nhat` **cùng cỡ** (nen.css:65-67).

## Cửa sổ mã (`.ma`), nguồn nen.css:147-151

Nền `--muc-2`, viền `--vien-toi`, bo 8px, bóng `0 24px 48px -24px rgba(0,0,0,.5)`. Thanh đầu cao 42px, 3 chấm tròn 10px. Font `--f-ma-that`.

## Hero, nguồn 10-hero.css:3-13

Nền trắng; tiêu đề cỡ `--h-lon`; lưới 2 cột `58fr / 42fr`, gap 24px. Site gốc có hình nền chảy từ góc phải trên, mờ dần sang trái (mask `linear-gradient(90deg, transparent 0%, #000 34%)`). Prototype dùng hình hoặc khối màu giữ chỗ, **không** dùng ảnh của site gốc.

## Màn System Design (8 khối của `/nqdev:nqdev-design-to-artifact`)

Giữ đủ 8 khối bắt buộc của `/nqdev:nqdev-design-to-artifact` (không bỏ khối nào). Lấy giá trị như bảng dưới; phần site gốc **không có** thì giữ mẫu mặc định của `/nqdev:nqdev-design-to-artifact`, tô theo token theme, và ghi "không có ở site gốc, xấp xỉ" trong comment.

| # | Khối | Giá trị theme | Không có ở site gốc |
|---|---|---|---|
| 1 | Màu + token | Primary `--xanh` (hover `--xanh-hover`, chữ `--xanh-dam`, nền nhạt `--xanh-nen`); Accent `--nuoc`; Neutral `--trang`/`--giay`/`--vien`/`--chu`/`--chu-phu`/`--chu-nhat`; nền tối `--muc`/`--muc-2`; Danger `--do`; bóng `--bong`; bo 0/4/6/8/16/999 | Warning, success, info riêng (dùng `--xanh` cho success, `--nuoc` cho info; warning xấp xỉ) |
| 2 | Chữ | Be Vietnam Pro; Display `--h-lon`, H1–H4 weight 400, Body 16/1.45, Body Large 18/1.4, Small 14–15, Overline = nhãn mục 14/600 | H5–H6 (xấp xỉ theo thang, weight 500) |
| 3 | Form controls | Nút chính/phụ/trắng/nhỏ, link mũi tên; ô text/select/textarea với hover, focus, lỗi (mục Ô nhập) | Ghost, Danger, Loading, Disabled, checkbox/radio/toggle (tô bằng token) |
| 4 | Icon + avatar | Icon nét 1.75, 16/18px | Avatar (giữ mẫu, bo tròn, chấm trạng thái dùng `.cham`) |
| 5 | Component nền | Huy hiệu xanh/viền, thẻ sáng/tối, header, accordion FAQ (`details/summary`), cửa sổ mã | Alert, toast, tab, phân trang, modal, bảng (tô bằng token, viền `--vien`, bo 8) |
| 6 | Trạng thái UI | Không có | Skeleton, empty state, lỗi kết nối (giữ mẫu) |
| 7 | Bố cục, khoảng cách, chuyển động | Khung 1232+33, `--cach-khoi`, lưới 2/3/4, breakpoint **900/640** (phụ 1100), cao control 40/46/48, thời gian .15/.2/.25s, hiện dần .5–.9s, easing `--em` | Thang breakpoint 768/1024/1280 của `/nqdev:nqdev-design-to-artifact`: ghi rõ theme dùng 640/900/1100 |
| 8 | Quy tắc chung | Tiếng Việt; chữ hiển thị trong HTML; tôn trọng `prefers-reduced-motion`; focus `--nuoc`; brand **hư cấu** (xem SKILL.md) | — |
