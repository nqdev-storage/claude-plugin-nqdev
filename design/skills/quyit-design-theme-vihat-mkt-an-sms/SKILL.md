---
name: quyit-design-theme-vihat-mkt-an-sms
description: Theme `vihat-mkt-an-sms` cho /nqdev:nqdev-design-to-artifact. Cung cấp design token (màu xanh lá + navy, font Be Vietnam Pro, bo góc, khoảng cách, chuyển động), quy chuẩn component và mẫu .theme.json trích từ site marketing gốc, để dựng prototype đúng phong cách đó. Dùng khi chạy `/nqdev:nqdev-design-to-artifact` với `--themes=vihat-mkt-an-sms`, hoặc khi người dùng nói "dùng theme vihat-mkt-an-sms", "design theo phong cách vihat-mkt-an-sms", "áp theme vihat-mkt-an-sms cho prototype".
license: Proprietary
compatibility: Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai
version: 1.1.0
author: QuyIT Platform
created_date: 2026-12-24
updated_date: 2026-12-24
allowed-tools: Read Grep Glob Write
argument-hint: "[--themes=vihat-mkt-an-sms]"
disable-model-invocation: false
user-invocable: true
model: inherit
metadata:
  author: QuyIT Platform
  version: "1.1.0"
  created_date: "2026-12-24"
  updated_date: "2026-12-24"
  audience: developers
---

# Theme `vihat-mkt-an-sms`

Phần mở rộng theme cho `/nqdev:nqdev-design-to-artifact`. Skill này tự chứa: mọi giá trị nằm trong thư mục skill, không cần file nào khác.

## Khi nào dùng

- `/nqdev:nqdev-design-to-artifact` được gọi với `--themes=vihat-mkt-an-sms`, hoặc `docs/prototype/.theme.json` đang có `"theme": "vihat-mkt-an-sms"`.
- Tên này không có trong bảng "Known themes" của `/nqdev:nqdev-design-to-artifact`. **Skill này thay cho official docs** của theme: đọc token từ đây, không hỏi link docs, không tra web, không đoán từ trí nhớ.

## Gọi trực tiếp (không truyền tham số)

Khi người dùng gọi thẳng `/quyit-design-theme-vihat-mkt-an-sms` (skill không nhận tham số, theme luôn là `vihat-mkt-an-sms`):

1. Tìm thư mục prototype ở root dự án: `docs/prototype/`.
2. **Không có** `docs/prototype/` → không tạo file nào. Tóm tắt theme (nét nhận diện bên dưới) và gợi ý chạy `/nqdev:nqdev-design-to-artifact --themes=vihat-mkt-an-sms` để dựng bộ prototype.
3. **Có** `docs/prototype/`, đọc `docs/prototype/.theme.json`:
   - Chưa có file → chép [assets/theme.json](assets/theme.json) thành `docs/prototype/.theme.json`, thay `saved` bằng ngày hôm nay.
   - Đã có, `theme` là `vihat-mkt-an-sms` → giữ nguyên, báo theme đã được lưu.
   - Đã có, theme khác → **không ghi đè**; hỏi người dùng có muốn đổi theme cả bộ không, đổi thì chạy `/nqdev:nqdev-design-to-artifact --themes=vihat-mkt-an-sms` (skill đó đổi theme toàn bộ màn, không chỉ file `.theme.json`).
4. Chỉ ghi `.theme.json`; không sửa `_gen/frame.html` hay màn nào. Báo người dùng các lần chạy `/nqdev:nqdev-design-to-artifact` sau sẽ tự dùng theme đã lưu.

## Thành phần

| File | Nội dung |
|---|---|
| [assets/tokens.css](assets/tokens.css) | Khối `:root` dán thẳng vào `_gen/frame.html` |
| [assets/theme.json](assets/theme.json) | Mẫu `docs/prototype/.theme.json` (`tokens`, `radii`, `weights` cho `lint_theme.py`) |
| [references/tokens.md](references/tokens.md) | Nghĩa từng token, quy tắc màu/chữ/bố cục/chuyển động, ngoại lệ drift |
| [references/components.md](references/components.md) | Thông số component + nội dung 8 khối của màn System Design |

## Cách áp dụng (trong luồng `/nqdev:nqdev-design-to-artifact`)

1. **Lưu theme**: chép [assets/theme.json](assets/theme.json) thành `docs/prototype/.theme.json`, thay `saved` bằng ngày hôm nay. Không thêm `"approximate": true` (token đo từ CSS thật). Theme đã lưu khác tên → làm theo bảng "Resolving the theme" của `/nqdev:nqdev-design-to-artifact` (hỏi người dùng).
2. **Token**: thay khối `:root` của `_gen/frame.html` bằng [assets/tokens.css](assets/tokens.css). Header file: `<!-- Theme: vihat-mkt-an-sms (skill quyit-design-theme-vihat-mkt-an-sms) -->`.
3. **Font**: nạp Google Fonts `Be Vietnam Pro` 400/500/600 (và `Geist Mono` 400/500 nếu có cửa sổ mã) bằng `<link>`; không có mạng thì để rơi về `system-ui`. Không nhúng file font.
4. **Component**: dựng theo [references/components.md](references/components.md): đúng cao, đệm, bo góc, trạng thái hover/focus, biến thể nền sáng/nền tối. Tên class tuỳ prototype, giá trị phải khớp.
5. **System Design**: đủ 8 khối theo bảng cuối [references/components.md](references/components.md); phần site gốc không có thì giữ mẫu của `/nqdev:nqdev-design-to-artifact`, tô bằng token, ghi "xấp xỉ".
6. **Kiểm tra**: chạy `lint_theme.py` của `/nqdev:nqdev-design-to-artifact`. Gradient khối tối, bóng xanh của nút chính và header kính là ngoại lệ đã ghi trong [references/tokens.md](references/tokens.md), mục "Ngoại lệ"; mọi cảnh báo khác phải sửa.

## Nét nhận diện (không được làm lệch)

- Tiêu đề **mỏng** (weight 400, letter-spacing `-0.02em`); chỉ dùng weight 400/500/600.
- Chữ xanh trên nền sáng là `--xanh-dam`; `--xanh` chỉ làm nền nút, viền, chấm.
- Thẻ phẳng: nền trắng + viền 1px `--vien`, không bóng; hover chỉ đổi viền sang `--xanh`.
- Khối xen kẽ trắng / `--giay`; khối tối nền `--muc` với ánh xanh lá + xanh nước.
- Focus-visible: viền 2px `--nuoc`, cách 2px.
- Chuyển động ngắn, ease-out `--em`, chỉ `transform`/`opacity`/màu, tôn trọng `prefers-reduced-motion`.

## Ràng buộc thương hiệu

- Theme chỉ mang **phong cách** (token + component). Prototype dùng **tên thương hiệu hư cấu**, logo giữ chỗ tự vẽ; không dùng tên, logo, ảnh, số điện thoại hay nội dung của thương hiệu gốc. Điều này khớp quy tắc "không mạo danh tổ chức thật" của `/nqdev:nqdev-design-to-artifact`.
- Skill không kèm ảnh, logo, file font.

## Giới hạn

- Token đo từ CSS site gốc ngày 2026-12-24; site đổi thì cập nhật skill (tăng `version`, `updated_date`, ghi `CHANGELOG.md`).
- Site gốc không có màu warning/success/info riêng, không có H5–H6, avatar, toggle, modal, bảng dữ liệu: phần đó là xấp xỉ theo token.
