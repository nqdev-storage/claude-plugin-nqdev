# 6 công cụ cho Claude Code nên cài thử

Mình đã chọn từ bộ công cụ đang cài trên máy ra 6 cái có ích cho việc code hằng ngày. Bạn không cần cài hết.

**Nên cài gì trước:** plugin `nqdev`. Cài mất hai lệnh, không cần token, và dùng được ngay cho việc sửa bug, review và viết mô tả MR. Sau đó chọn thêm theo nhu cầu:

| Bạn đang gặp | Cài |
|---|---|
| Muốn có quy trình rõ ràng khi làm tính năng, sửa bug, review | [1. `nqdev`](#_1-nqdev-quy-trình-code-từ-yêu-cầu-đến-mr) |
| Viết prompt xong Claude hiểu sai ý | [2. `vhs`](#_2-vhs-chỉnh-prompt-trước-khi-chạy) |
| Claude viết quá nhiều code cho một việc nhỏ | [3. `ponytail`](#_3-ponytail-giữ-code-ngắn) |
| Output của git, test, grep chiếm nhiều token | [4. RTK](#_4-rtk-rút-gọn-output-của-lệnh) |
| Nhận một codebase lạ, cần hiểu nhanh | [5. Graphify](#_5-graphify-bản-đồ-của-codebase) |
| Muốn Claude tự mở trình duyệt kiểm tra giao diện | [6. Playwright MCP](#_6-playwright-mcp-để-claude-tự-kiểm-tra-trên-trình-duyệt) |

Lệnh bắt đầu bằng `/` gõ trong phiên Claude Code, các lệnh còn lại gõ trong terminal.

## 1. nqdev: quy trình code từ yêu cầu đến MR

Gồm 16 skill và 7 slash command, đi từ viết BRD, lập plan, code, test, review tới release note. Workflow dừng chờ bạn duyệt sau mỗi bước.

```bash
claude plugin marketplace add https://github.com/nqdev-storage/claude-plugin-nqdev.git
claude plugin install nqdev@nqdev-marketplace
```

Dùng thử:

```
/nqdev:nqdev-code-review
/nqdev:nqdev-merge-request-writer --base=main
/nqdev:nqdev-task-flow bugfix <dán thông báo lỗi>
```

**Lưu ý:** hai lệnh đầu chỉ đọc, hợp để làm quen. Riêng `/nqdev:sync-git-ship` có commit và push, nên đọc kỹ trước khi dùng. Các lệnh `jira` cần bạn tự tạo API token.

## 2. vhs: chỉnh prompt trước khi chạy

Skill `trietnm-prompt-tuner` nhận prompt thô, bổ sung context lấy từ repo đang mở và viết lại cho đủ ý. Nó luôn hỏi lại trước khi chạy. Plugin còn có `trietnm-user-doc-writer` để viết tài liệu hướng dẫn sử dụng từ source code.

```bash
# Bỏ qua dòng đầu nếu đã thêm marketplace ở mục 1
claude plugin marketplace add https://github.com/nqdev-storage/claude-plugin-nqdev.git
claude plugin install vhs@nqdev-marketplace
```

Dùng thử:

```
/vhs:trietnm-prompt-tuner api lấy danh sách đơn hàng chạy chậm, tối ưu giúp tôi
```

**Lưu ý:** việc nhỏ, rõ ràng thì cứ gõ thẳng, không cần qua bước này.

## 3. ponytail: giữ code ngắn

Plugin hướng Claude tới thay đổi nhỏ nhất giải quyết trọn vấn đề: dùng lại thứ có sẵn trong repo, không thêm thư viện hay lớp trừu tượng khi chưa cần.

Gửi lần lượt hai lệnh:

```
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```

Dùng thử:

```
/ponytail-review
/ponytail lite
```

Lệnh đầu review thay đổi hiện tại, lệnh sau chuyển sang mức nhẹ. Muốn tắt, nói "stop ponytail".

**Lưu ý:** plugin tự bật ở mỗi phiên. Hook của nó cần Node.js trong PATH.

## 4. RTK: rút gọn output của lệnh

RTK đứng giữa Claude và terminal, lọc bớt output của các lệnh như `git status` hay `grep` trước khi đưa vào context. Sau khi cài hook, lệnh được chuyển qua RTK tự động.

```bash
# Windows
winget install rtk-ai.rtk
rtk init -g
```

macOS: `brew install rtk-ai/tap/rtk`, rồi `rtk init -g`. Khởi động lại Claude Code sau khi cài.

Kiểm tra và xem số token tiết kiệm được:

```bash
rtk --version
rtk gain
```

**Lưu ý:**
- Có một dự án khác trùng tên. Nếu `rtk gain` báo lỗi, bạn đã cài nhầm.
- Output đã bị lọc, nên khi debug mà thấy thiếu thông tin, chạy `rtk proxy <lệnh>` để xem bản gốc.
- RTK sửa lệnh trước khi chạy, nên ở auto mode của Claude Code đôi khi lệnh bị chặn và phải gửi lại.
- Bản mặc định có thành phần dùng giấy phép BUSL-1.1. Nếu cần bản chỉ dùng Apache-2.0, xem [hướng dẫn cài đặt của RTK](https://github.com/rtk-ai/rtk/blob/develop/docs/guide/getting-started/installation.md).

## 5. Graphify: bản đồ của codebase

Graphify quét repo và dựng thành đồ thị quan hệ giữa các file, hàm và tài liệu. Sau đó bạn hỏi về kiến trúc hoặc đường đi giữa hai thành phần mà Claude không phải dò lại từ đầu.

Cần Python từ 3.11.5 đến 3.14.

```bash
winget install astral-sh.uv    # Windows, nếu chưa có uv
uv tool install graphifyy      # đúng là hai chữ y
graphify install
```

Dùng thử, trong thư mục repo:

```
/graphify .
```

**Lưu ý:** theo tài liệu của dự án, code được phân tích ngay trên máy, còn tài liệu, PDF và ảnh được gửi tới model của trợ lý AI bạn đang dùng. Kết quả nằm trong `graphify-out/`; cân nhắc thêm thư mục này vào `.gitignore`.

## 6. Playwright MCP: để Claude tự kiểm tra trên trình duyệt

Claude mở trang, bấm, điền form, đọc lỗi console và chụp màn hình. Hợp để tái hiện bug giao diện hoặc kiểm tra lại sau khi sửa.

Cần Node.js.

```bash
claude mcp add --scope user playwright -- npx -y @playwright/mcp@latest
```

Dùng thử:

> Mở http://localhost:3000/login bằng Playwright, đăng nhập sai mật khẩu và cho tôi biết giao diện hiển thị gì, console có lỗi không.

**Lưu ý:** chỉ dùng với môi trường dev hoặc staging và tài khoản test. Claude thao tác thật trên trang.

## Trước khi cài

- Plugin, hook và MCP chạy với quyền của bạn trên máy. Chỉ cài từ đúng nguồn ghi ở trên.
- Mỗi người tự tạo token. Không gửi token qua chat và không đưa vào repo.
- Cài từng cái một, dùng vài ngày rồi mới thêm. Càng nhiều công cụ thì context càng tốn và càng khó biết lỗi do đâu.
- Xem plugin đã cài: `claude plugin list`. Xem MCP: `claude mcp list`.

## Nguồn

- [nqdev-marketplace](https://github.com/nqdev-storage/claude-plugin-nqdev) (gồm `nqdev` và `vhs`)
- [ponytail](https://github.com/DietrichGebert/ponytail)
- [RTK](https://github.com/rtk-ai/rtk)
- [Graphify](https://github.com/Graphify-Labs/graphify)
