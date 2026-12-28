# nqdev-write-plan

Viết **execution plan** (trước khi làm) hoặc **nhật ký công việc** (sau khi làm) thành file markdown trong `plans/` ở gốc repo, và giữ plan khớp tiến độ thật cho tới khi xong.

- **Phiên bản:** 1.15.0 · **Tác giả:** QuyIT Platform · **License:** MIT
- **Hỗ trợ:** Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai

## Dùng khi nào

- Trước khi code một task phức tạp: "viết execution plan cho việc X", "lên kế hoạch rồi ghi vào plans".
- Khi quy trình yêu cầu plan được duyệt trước khi code (VD Development Workflow Policy do `nqdev-init-agents` sinh ra).
- Sau khi xong một chuỗi thay đổi: "log công việc vừa làm", "lưu lại những gì vừa làm".
- Khi đang làm: "cập nhật trạng thái plan", "ghi nhận thời gian làm vào plan".

Không dùng để bàn kế hoạch trong chat, viết BRD/PRD (`nqdev-brd-prd-writer`) hay estimate (`nqdev-requirement-estimator`).

## Đầu vào / Đầu ra

| | |
|---|---|
| **Đầu vào** | Mô tả công việc (sắp làm hoặc vừa làm), context phiên làm việc, `git status` / `git log` nếu có |
| **Đầu ra** | File `plans/<stt>-<YYYY-MM-DD>-<slug>.md` mới hoặc được cập nhật, kèm link và tóm tắt 1–2 dòng |

## Cài đặt

| Tool | Thư mục project | Thư mục global |
|---|---|---|
| Claude Code | `.claude/skills/nqdev-write-plan/` | `~/.claude/skills/nqdev-write-plan/` |
| OpenCode | `.opencode/skills/nqdev-write-plan/` (hoặc `.agents/skills/`) | `~/.config/opencode/skills/nqdev-write-plan/` |
| Gemini CLI | `.gemini/skills/nqdev-write-plan/` (hoặc `.agents/skills/`) | `~/.gemini/skills/nqdev-write-plan/` |
| Codex CLI | `.agents/skills/nqdev-write-plan/` | `~/.agents/skills/nqdev-write-plan/` |
| Claude.ai | Import file `.skill` trong Settings → Skills | |

## Hành vi theo tool

- **Claude Code:** `allowed-tools` cho phép đọc/ghi file, `mkdir` và một số lệnh git chỉ đọc mà không phải hỏi.
- **OpenCode / Gemini CLI / Codex CLI:** bỏ qua `allowed-tools`; quyền theo cấu hình của tool. Gemini CLI hỏi trước khi kích hoạt skill.
- **Claude.ai:** thường không có repo, nên skill trả nội dung plan trong chat kèm tên file đề xuất thay vì ghi file.

## Theo dõi thời gian

- Plan Pre bắt buộc có `estimated_hours` khi lập: giờ, làm tròn 0.5, là tổng end-to-end của mô hình AI làm và DEV review (xem `nqdev-requirement-estimator`), gồm cả phân tích và bàn giao.
- Plan Pre tách ước lượng thành `estimated_ai_hours` và `estimated_dev_hours` (cộng lại bằng `estimated_hours`), và ghi dòng baseline đã dùng ở `estimate_baseline`; không có dòng khớp thì để `[]`. Nghiệm thu (Testing) nằm ngoài ước lượng của plan.
- Plan trên 2h nhân **hệ số 0.3** vào giờ AI, giữ nguyên giờ DEV; việc lặp cùng khuôn (từ 3 phần) tính đủ phần đầu, mỗi phần sau 25%. Giữ hệ số 1 khi AI không tự kiểm tra được, tích hợp thiếu tài liệu, thanh toán/bảo mật hoặc yêu cầu chưa chốt. Hệ số ghi ở hàng Tổng; không dùng để báo giá khách hàng hay xếp lịch DEV.
- Bảng Tiến độ luôn có dòng **0 "Phân tích và lập plan"** (bắt đầu từ mốc ghi ngay đầu phiên, kết thúc lúc plan được duyệt) và dòng cuối **"Bàn giao: commit, push, MR, tracker"**, để thời gian trước khi có plan và sau khi code xong không bị mất.
- Ngay trước dòng bàn giao luôn có dòng **"DEV review"**: số phút DEV thật sự đọc plan, đọc diff, chạy thử và góp ý, do DEV cho biết (agent không tự đoán; không có số thì ghi `chưa đo`). Số này tính vào Tổng, và hàng Tổng tách `AI <x> phút · DEV <y> phút`.
- Không có mốc thật thì hỏi người dùng, mốc suy ra được ghi chú rõ và không được chồng lên mốc thật của bước khác. Worklog bên ngoài (Jira) lấy số từ plan; người dùng log số khác thì phần chênh ghi ở hàng Tổng.
- Mỗi lần làm một task, agent ghi mốc **Bắt đầu / Kết thúc** (`YYYY-MM-DD HH:mm`) và **Delta** (số phút thô) vào bảng **Tiến độ**, người dùng xác nhận. Task làm qua nhiều lần thì mỗi lần một dòng, nên thời gian chờ review không được tính.
- `time_spent_hours` = tổng Delta của mọi task (kể cả task `bỏ`), đổi ra giờ và làm tròn 0.25h. Chỉ làm tròn ở Tổng, không làm tròn từng dòng.
- Giờ vẫn là đơn vị gốc; kèm quy đổi MD (1 MD = 8h) ở `estimated_md` / `time_spent_md` và hàng Tổng: giờ đã làm tròn ÷ 8, làm tròn 0.125 MD gần nhất (nửa bước làm tròn lên, giờ > 0 thì tối thiểu 0.125).
- Vượt ước lượng thì chỉ ghi nhận; ước lượng lại phải do người dùng quyết định và được ghi vào Nhật ký thay đổi plan.

## File giao việc

- Bảng Tiến độ của mọi plan có cột **Assign** ghi ai làm từng bước: `claude`, `opencode` hoặc tên người.

- Chỉ dùng cho **plan lớn** (≥ 10 bước, hoặc ước lượng ≥ 40h, hoặc có bước chạy song song / giao agent khác): lúc duyệt, skill đề xuất, người dùng chốt và ghi `assign_tasks: true`. Việc nhỏ làm thẳng theo plan.
- Plan lớn được duyệt (`status: approved`) thì điền bảng **Giao việc** (agent, lô, phụ thuộc) và sinh `.claude/assign-tasks/<tên plan>.jsonl`, mỗi bước một dòng. `nqdev-task-flow` đọc file này để chạy theo lô.
- Plan lớn có thể giao **bước backend đơn giản, nghiệp vụ đã rõ, cho OpenCode** (frontend luôn giữ cho Claude; Ghi chú nêu điều kiện hoàn thành) (`assign_opencode: true`, chốt lúc duyệt): bước sửa ≤ 2 file, theo mẫu có sẵn, không cần thiết kế, không đụng bảo mật/DB/kiến trúc/API. Bước phức tạp giữ cho Claude. Agent điều phối in lệnh `opencode run` để người dùng chạy tay, không tự chạy.
- File `.jsonl` chỉ là danh sách điều phối (không commit); mọi thông tin vẫn nằm trong plan. Mất hoặc lệch thì sinh lại từ plan.

## Giới hạn

- Chỉ ghi điều có thật trong phiên; không tự suy ra commit hash hay kết quả test.
- Agent không có đồng hồ đo giờ làm: mốc thời gian lấy từ giờ hệ thống, thời điểm tin nhắn hoặc commit, cần người dùng xác nhận. Không ai xác nhận thì dòng đó được đánh dấu "ước lượng, chưa xác nhận".
- Không tự commit file plan.
- Skill vẫn để model tự kích hoạt (`disable-model-invocation` không bật) để có thể đề xuất ghi plan; việc ghi file luôn cần người dùng đồng ý hoặc quy trình yêu cầu.

## Cấu trúc

```text
nqdev-write-plan/
├── SKILL.md
├── README.md
├── CHANGELOG.md
└── references/
    └── example-plan.md
```
