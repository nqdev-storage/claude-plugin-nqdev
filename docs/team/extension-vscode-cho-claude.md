# 7 extension VS Code nên cài khi dùng Claude Code

Khi Claude viết phần lớn code, việc của bạn chuyển sang đọc, kiểm tra và quyết định. Bảy extension dưới đây giúp phần đó nhanh hơn. Bạn không cần cài hết.

**Nên cài gì trước:** extension Claude Code chính thức, nếu bạn vẫn đang chạy Claude trong terminal. Sau đó chọn thêm theo nhu cầu:

| Bạn đang gặp | Cài |
|---|---|
| Khó xem Claude đã sửa gì, muốn duyệt từng thay đổi | [1. Claude Code](#_1-claude-code-duyệt-thay-đổi-ngay-trong-editor) |
| Muốn Claude tự mở trang web và kiểm tra giao diện | [2. Integrated Browser MCP](#_2-integrated-browser-mcp-claude-dùng-trình-duyệt-trong-vs-code) |
| Claude sửa xong mới phát hiện file còn lỗi | [3. Error Lens](#_3-error-lens-thấy-lỗi-ngay-tại-dòng-code) |
| Phải đọc log, HAR, JSON lớn trước khi hỏi Claude | [4. Dev Tools Viewer](#_4-dev-tools-viewer-đọc-log-har-json-dễ-hơn) |
| Claude viết plan, tài liệu có sơ đồ Mermaid | [5. Offline Markdown Preview](#_5-offline-markdown-preview-xem-plan-và-tài-liệu) |
| Muốn Claude vẽ và sửa sơ đồ | [6. Draw.io Integration](#_6-drawio-integration-sơ-đồ-claude-sửa-được) |
| Có cả tài khoản công ty và cá nhân, hay dùng nhầm | [7. AgentPool](#_7-agentpool-tách-tài-khoản-claude-công-ty-và-cá-nhân) |

Lệnh `code` gõ trong terminal. Bạn cũng có thể tìm theo ID trong tab Extensions của VS Code.

## 1. Claude Code: duyệt thay đổi ngay trong editor

Đây là Claude Code bạn vẫn dùng trong terminal, chung phiên làm việc, cài đặt và MCP. Khác ở chỗ bạn xem được diff, nhận xét thẳng lên plan và quay code về một tin nhắn trước đó.

```bash
code --install-extension anthropic.claude-code
```

Dùng thử:

- Bôi đen một đoạn code rồi hỏi. Claude biết file và đoạn bạn đang chọn.
- Gõ `@` để đưa file, thư mục hoặc output terminal vào câu hỏi.
- Ở một dòng đang báo lỗi, chọn **Fix with Claude Code**.

**Lưu ý:** phiên mới thường bắt đầu ở chế độ Auto, tức là Claude tự chạy những việc nó đánh giá là ít rủi ro. Muốn duyệt từng thay đổi thì chuyển sang Manual. Extension không chạy khi workspace ở Restricted Mode.

## 2. Integrated Browser MCP: Claude dùng trình duyệt trong VS Code

Claude mở trang trong trình duyệt có sẵn của VS Code, bấm, điền form, đọc console và chụp màn hình. Bạn thấy trang ngay trong một tab editor.

```bash
code --install-extension thimo.integrated-browser-mcp
```

Cần VS Code từ 1.112 và Node.js trong PATH. Extension tự thêm MCP server vào `~/.claude.json` ở lần chạy đầu. Nếu Claude chưa thấy công cụ, mở phiên mới.

Dùng thử:

> Dùng integrated-browser-mcp mở http://localhost:3000, chụp màn hình ở khổ 390px và cho tôi biết console có lỗi không.

**Lưu ý:**
- Claude chạy được JavaScript trên trang và dùng phiên đăng nhập của trình duyệt này. Chỉ dùng với môi trường dev hoặc staging và tài khoản test.
- Mặc định Claude chỉ điều khiển tab do nó mở. Đừng bật `integratedBrowserMcp.allowAllExistingTabs` nếu không thật sự cần.
- Nó làm việc tương tự Playwright MCP. Chọn một trong hai để Claude khỏi phân vân: cái này khi muốn nhìn trang ngay trong VS Code, Playwright khi muốn trình duyệt riêng.

## 3. Error Lens: thấy lỗi ngay tại dòng code

Error Lens tô sáng cả dòng có lỗi hoặc cảnh báo và in thông báo ở cuối dòng. Mở file Claude vừa sửa là thấy ngay chỗ hỏng, không phải rê chuột hay mở tab Problems.

```bash
code --install-extension usernamehw.errorlens
```

Dùng thử: mở một file Claude vừa sửa. Thấy dòng báo lỗi thì chọn **Fix with Claude Code** ở mục 1.

**Lưu ý:** Error Lens chỉ hiển thị lại lỗi do extension ngôn ngữ hoặc linter báo (C#, ESLint, Pylance...), nên bạn vẫn cần cài các extension đó. Thấy rối thì chạy lệnh **Error Lens: Toggle (Enable/Disable) Everything**.

## 4. Dev Tools Viewer: đọc log, HAR, JSON dễ hơn

Extension của ViHAT, mở log, HAR, JSON, JSON Lines, CSV, Markdown và SVG bằng trình xem riêng, chỉ đọc. Nó giúp bạn tìm đúng đoạn cần hỏi thay vì đưa cả file cho Claude.

```bash
code --install-extension vihatsoftware.dev-tools-viewer
```

Dùng thử:

1. Chuột phải vào file log hoặc HAR, chọn **DevTools: Open in Viewer**.
2. Tìm request hoặc dòng lỗi liên quan.
3. Chỉ gửi đoạn đó cho Claude và hỏi nguyên nhân.

**Lưu ý:** file được xử lý trên máy, không tải lên đâu. Nhưng HAR và log hay chứa cookie, token và số điện thoại khách hàng, nên xoá chúng trước khi dán vào Claude.

## 5. Offline Markdown Preview: xem plan và tài liệu

Claude hay trả kết quả bằng file Markdown: plan, BRD, tài liệu. Extension này hiển thị cả sơ đồ Mermaid và công thức, có mục lục, và xuất được HTML, PDF.

```bash
code --install-extension bowlerr.offline-markdown-preview
```

Dùng thử:

> Vẽ luồng đăng nhập của dự án này thành sơ đồ Mermaid, ghi vào draft/login-flow.md.

Mở file đó, preview sẽ tự hiện.

**Lưu ý:** nếu không thích preview tự mở, tắt `offlineMarkdownViewer.preview.autoOpen`. Theo tài liệu của dự án, nội dung file không bị gửi đi đâu.

## 6. Draw.io Integration: sơ đồ Claude sửa được

File `.drawio` là XML, nên Claude tạo và sửa được như code, còn bạn chỉnh bằng chuột ngay trong VS Code. Thay đổi cũng xem được trong git diff.

```bash
code --install-extension hediet.vscode-drawio
```

Dùng thử:

> Đọc code phần thanh toán và vẽ sơ đồ các service liên quan vào docs/payment.drawio.

Mở file để xem và kéo lại bố cục nếu cần.

**Lưu ý:** dùng `.drawio` thay vì `.drawio.png` để diff đọc được. Sơ đồ nhỏ thì Mermaid ở mục 5 gọn hơn.

## 7. AgentPool: tách tài khoản Claude công ty và cá nhân

AgentPool hiện quota của từng tài khoản Claude Code trên status bar và gán tài khoản theo workspace: dự án công ty chạy bằng tài khoản công ty, dự án riêng chạy bằng tài khoản cá nhân. Nếu bạn chỉ có một tài khoản thì không cần cài.

**Lưu ý:** đọc trước khi cài.
- Extension lưu đăng nhập của các tài khoản trên máy bạn và tự gia hạn chúng. [Tài liệu của Claude Code](https://code.claude.com/docs/en/legal-and-compliance) không cho ứng dụng bên thứ ba lưu thông tin đăng nhập Claude.ai, nên bạn cần tự cân nhắc rủi ro với tài khoản của mình.
- Chỉ thêm tài khoản của chính bạn, không dùng chung với người khác. Hỏi người quản lý trước khi thêm tài khoản công ty.

```bash
code --install-extension tranhoaihung.agent-pool
```

Cài xong, tắt tính năng tự đổi tài khoản khi gần hết quota (mặc định đang bật). Thêm vào `settings.json` của VS Code:

```json
"agentPool.autoSwitch.enabled": false
```

Dùng thử:

1. Mở dự án công ty, chạy lệnh **AgentPool: Account group for this workspace…** và tạo nhóm `Company`.
2. Chọn tài khoản công ty cho nhóm, rồi reload cửa sổ.
3. Gõ `/status` trong phiên Claude để kiểm tra đúng tài khoản.

**Lưu ý:**
- Theo README, extension không có server riêng và chỉ gọi tới Anthropic và OpenAI. Nó đọc quota qua endpoint không chính thức nên có thể hỏng bất cứ lúc nào.
- Nhóm công ty không nhận `CLAUDE.md`, `settings.json` và hook cá nhân của bạn, nên Claude có thể làm việc khác với bình thường.
- Trước khi gỡ, xoá các tài khoản bằng **AgentPool: Remove account** và tắt `agentPool.claude.handoff.enabled`. Gỡ xong, kiểm tra thư mục `~/.agent-pool/` và mục `claudeCode.environmentVariables` trong cài đặt VS Code xem còn sót gì không.

## Trước khi cài

- Extension chạy với quyền của bạn trên máy. Kiểm tra đúng ID như trong bài, vì tên hiển thị có thể trùng.
- Cài từng cái một, dùng vài ngày rồi mới thêm.
- Xem extension đã cài: `code --list-extensions`. Gỡ: `code --uninstall-extension <id>`.

## Nguồn

- [Claude Code](https://marketplace.visualstudio.com/items?itemName=anthropic.claude-code)
- [Integrated Browser MCP](https://marketplace.visualstudio.com/items?itemName=thimo.integrated-browser-mcp)
- [Error Lens](https://marketplace.visualstudio.com/items?itemName=usernamehw.errorlens)
- [Dev Tools Viewer](https://marketplace.visualstudio.com/items?itemName=vihatsoftware.dev-tools-viewer)
- [Offline Markdown Preview](https://marketplace.visualstudio.com/items?itemName=bowlerr.offline-markdown-preview)
- [Draw.io Integration](https://marketplace.visualstudio.com/items?itemName=hediet.vscode-drawio)
- [AgentPool](https://marketplace.visualstudio.com/items?itemName=TranHoaiHung.agent-pool)
