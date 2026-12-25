---
name: quyit-design-theme-colorlib-adminator
description: Theme `colorlib-adminator` cho /nqdev:nqdev-design-to-artifact. Cung cấp design token cho cả chế độ sáng và tối (xanh dương #2563eb, nền slate, font Inter + Inter Tight + JetBrains Mono, card bo 14px, 3 mức mật độ, 8 màu nhấn), quy chuẩn component admin dashboard (sidebar, topbar, KPI card, bảng, form, alert, modal) và mẫu .theme.json trích từ template admin gốc, để dựng prototype đúng phong cách đó. Dùng khi chạy `/nqdev:nqdev-design-to-artifact` với `--themes=colorlib-adminator`, hoặc khi người dùng nói "dùng theme colorlib-adminator", "design theo phong cách adminator", "áp theme colorlib-adminator cho prototype".
license: Proprietary
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: 1.0.0
author: QuyIT Platform
created_date: 2026-12-24
updated_date: 2026-12-24
allowed-tools: Read Grep Glob Write
disable-model-invocation: false
user-invocable: true
model: inherit
metadata:
  author: QuyIT Platform
  version: "1.0.0"
  created_date: "2026-12-24"
  updated_date: "2026-12-24"
  audience: developers
---

# Theme `colorlib-adminator`

Phần mở rộng theme cho `/nqdev:nqdev-design-to-artifact`. Skill tự chứa: mọi giá trị nằm trong thư mục skill, không cần file nào khác.

## Khi nào dùng

- `/nqdev:nqdev-design-to-artifact` được gọi với `--themes=colorlib-adminator`, hoặc `docs/prototype/.theme.json` đang có `"theme": "colorlib-adminator"`.
- Tên này không có trong bảng "Known themes" của `/nqdev:nqdev-design-to-artifact`. **Skill này thay cho official docs** của theme: lấy token ở đây, không hỏi link docs, không tra web, không đoán từ trí nhớ.

## Gọi trực tiếp (không truyền tham số)

Khi người dùng gọi thẳng `/quyit-design-theme-colorlib-adminator`. Skill không nhận tham số, theme luôn là `colorlib-adminator`.

1. Tìm thư mục prototype ở root dự án: `docs/prototype/`.
2. **Không có** `docs/prototype/`: không tạo file nào. Tóm tắt theme (theo mục "Nét nhận diện" bên dưới) và gợi ý chạy `/nqdev:nqdev-design-to-artifact --themes=colorlib-adminator`.
3. **Có** `docs/prototype/`: đọc `docs/prototype/.theme.json`.
   - Chưa có file: chép [assets/theme.json](assets/theme.json) thành `docs/prototype/.theme.json`, thay `saved` bằng ngày hôm nay.
   - Đã có và `theme` là `colorlib-adminator`: giữ nguyên, báo theme đã được lưu.
   - Đã có nhưng là theme khác: **không ghi đè**. Hỏi người dùng có muốn đổi theme cho cả bộ không; nếu đổi thì chạy `/nqdev:nqdev-design-to-artifact --themes=colorlib-adminator`.
4. Chỉ ghi `.theme.json`. Không sửa `_gen/frame.html` hay màn nào.

## Thành phần

| File | Nội dung |
|---|---|
| [assets/tokens.css](assets/tokens.css) | Token sáng, tối và mật độ, dán thẳng vào `_gen/frame.html` |
| [assets/theme.json](assets/theme.json) | Mẫu `docs/prototype/.theme.json` (`tokens` gồm hex của cả hai chế độ, `radii`, `weights`) |
| [references/tokens.md](references/tokens.md) | Nghĩa từng token, quy tắc màu, màu nhấn, chữ, bố cục, mật độ, chuyển động, các ngoại lệ |
| [references/components.md](references/components.md) | Thông số component và nội dung 8 khối của màn System Design |

## Cách áp dụng (trong luồng `/nqdev:nqdev-design-to-artifact`)

1. **Lưu theme**: chép [assets/theme.json](assets/theme.json) thành `docs/prototype/.theme.json`, thay `saved` bằng ngày hôm nay. Không thêm `"approximate": true`, vì token đo từ CSS thật.
2. **Token**: thay khối `:root` của `_gen/frame.html` bằng toàn bộ [assets/tokens.css](assets/tokens.css), giữ cả khối `[data-theme=dark]` và `[data-density=…]`. Đặt `<html data-theme="light">`. Header file: `<!-- Theme: colorlib-adminator (skill quyit-design-theme-colorlib-adminator) -->`.
3. **Sáng / tối**: mọi màu đi qua biến, không viết hex trong component. Có công tắc đổi chế độ thì chỉ đổi `data-theme` trên `<html>`. Màn System Design phải xem được ở cả hai chế độ.
4. **Font**: nạp Google Fonts `Inter` 400/500/600/700, `Inter Tight` 500/600/700, `JetBrains Mono` 400/500 bằng `<link>`. Không có mạng thì để rơi về `system-ui`/`monospace`. Không nhúng file font.
5. **Component**: dựng theo [references/components.md](references/components.md), đúng đệm, bo góc và các trạng thái hover/focus/active/disabled. Tên class tuỳ prototype, nhưng giá trị phải khớp.
6. **System Design**: đủ 8 khối theo bảng cuối [references/components.md](references/components.md).
7. **Kiểm tra**: chạy `lint_theme.py` của `/nqdev:nqdev-design-to-artifact`. Gradient avatar, bóng slate, topbar kính là ngoại lệ đã ghi trong [references/tokens.md](references/tokens.md), mục "Ngoại lệ". Mọi cảnh báo khác phải sửa.

## Nét nhận diện (không được làm lệch)

- Khung admin: sidebar trắng 248px, topbar kính 60px, nền trang `--bg-body` (slate nhạt) để card trắng nổi lên.
- Card bo **14px**, viền 1px `--border` kèm bóng rất nhẹ `--shadow-card`. Nút, ô nhập và mục nav bo **8px**.
- Chữ UI nhỏ và dày: body 14px, control 13px. Tiêu đề dùng Inter Tight weight 700, letter-spacing âm.
- Nhãn kỹ thuật (eyebrow, header bảng, nhãn nhóm nav, phím tắt) dùng JetBrains Mono 10px VIẾT HOA, giãn chữ rộng.
- Màu ngữ nghĩa luôn đi theo cặp: chữ màu đậm trên nền `-soft`.
- Mục nav đang chọn: nền `--primary-soft`, chữ `--primary`, vạch trái 3px.
- Chuyển động ngắn (`.15–.24s`), nội dung hiện dần `rise-in`. Tôn trọng `prefers-reduced-motion`.

## Ràng buộc thương hiệu

- Theme chỉ mang **phong cách** (token và component). Prototype dùng **tên thương hiệu hư cấu** và logo giữ chỗ tự vẽ; không dùng tên, logo, ảnh hay nội dung của template gốc và nhà phát hành của nó. Điều này khớp quy tắc "không mạo danh tổ chức thật" của `/nqdev:nqdev-design-to-artifact`.
- Skill không kèm ảnh, logo hay file font.

## Giới hạn

- Token đo từ CSS của template gốc ngày 2026-12-24. Template đổi thì cập nhật skill: tăng `version`, đổi `updated_date`, ghi `CHANGELOG.md`.
- Các phần sau là **xấp xỉ**: H4–H6, checkbox/radio, toast, phân trang, skeleton, empty state; thứ tự màu series của chart; bản chế độ tối của màu nhấn tự chọn.
