# nqdev-brd-acceptance-review

Review nghiệm thu code đã giao cho người khác làm: đối chiếu với BRD/PRD theo bộ tiêu chí "Review dự án theo BRD v3.0" (traceability BR/AC, tiêu chí R01–R17, Red-flag Probes P1–P8 kiểm tĩnh, severity và SLA), rồi ghi báo cáo markdown vào `docs/brd-review/`.

- **Phiên bản:** 1.1.0 · **Tác giả:** QuyIT Platform · **License:** MIT
- **Hỗ trợ:** Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai

## Dùng khi nào

- Dev (hoặc agent khác) vừa làm xong một module, bạn cần biết code đã đúng và đủ BRD chưa trước khi UAT: "review theo BRD", "code đã khớp BRD chưa", "kiểm tra dev làm đúng yêu cầu chưa".
- Re-review sau khi dev sửa các finding của lần review trước.

Không dùng để review chất lượng diff/MR (`nqdev-code-review`), viết test case (`nqdev-test-case-writer`), viết hay sửa BRD (`nqdev-brd-prd-writer`), hay sửa code (`nqdev-feature-implementer`, `nqdev-bug-fixer`).

**Khác `nqdev-code-review` ở đâu:** `nqdev-code-review` hỏi "diff này có an toàn để merge không" (lỗi logic, bảo mật, hiệu năng, quy tắc repo). Skill này hỏi "tính năng đã làm có thoả từng BR/AC không", trả kết luận nghiệm thu theo thang Đạt / Đạt có điều kiện / Không đạt / Need Clarification.

## Đầu vào / Đầu ra

| | |
|---|---|
| **Đầu vào** | Bắt buộc: module BRD `docs/brd/<module>.md` (mã `BR-/AC-/UC-<MODULE>-<số>`). Phạm vi code: `--base=<nhánh>` (diff so với nhánh gốc), `--paths=<thư mục>`, hoặc diff/MR dán vào. Tuỳ chọn: `--prd=<file>`, `--rereview=<báo cáo cũ>` |
| **Đầu ra** | File `docs/brd-review/<YYYY-MM-DD>-<module>.md` gồm 5 phần: Tổng quan, Traceability và đánh giá (BR/AC, R01–R17, Probes), Findings (loại, severity, SLA, bằng chứng `file:line`), Kết luận theo điều kiện pass 7.3, Việc cần người kiểm. Trong chat: đường dẫn báo cáo, kết luận, số finding theo severity |

Ví dụ:

```text
/nqdev:nqdev-brd-acceptance-review orders --base=main
/nqdev:nqdev-brd-acceptance-review billing --paths=src/billing --prd=docs/prd/billing.md
/nqdev:nqdev-brd-acceptance-review orders --rereview=docs/brd-review/2026-12-01-orders.md
```

Thiếu BRD thì skill dừng và đề nghị viết BRD trước bằng `nqdev-brd-prd-writer`.

## Cài đặt

Cài cả bộ qua plugin: `claude plugin install nqdev@nqdev-marketplace`. Hoặc copy thư mục skill vào chỗ dưới đây:

| Tool | Thư mục project | Thư mục global |
|---|---|---|
| Claude Code | `.claude/skills/nqdev-brd-acceptance-review/` | `~/.claude/skills/nqdev-brd-acceptance-review/` |
| OpenCode | `.opencode/skills/nqdev-brd-acceptance-review/` (hoặc `.agents/skills/`) | `~/.config/opencode/skills/nqdev-brd-acceptance-review/` |
| Gemini CLI | `.gemini/skills/nqdev-brd-acceptance-review/` (hoặc `.agents/skills/`) | `~/.gemini/skills/nqdev-brd-acceptance-review/` |
| Codex CLI | `.agents/skills/nqdev-brd-acceptance-review/` | `~/.agents/skills/nqdev-brd-acceptance-review/` |
| Claude.ai | Import file `.skill` trong Settings → Skills | |

## Hành vi theo tool

- Skill chỉ đọc code và chỉ ghi một file báo cáo; không khai báo `allowed-tools`, quyền theo cấu hình của từng tool. Skill tự kích hoạt được khi yêu cầu khớp mô tả.
- **Claude.ai:** thường không có repo; dán BRD và diff vào chat, skill trả báo cáo trong chat thay vì ghi file.

## Giới hạn

- Không chạy ứng dụng hay test: kết luận dựa trên đọc code và tài liệu. Probe P1–P8 là dấu hiệu từ code, người vẫn phải chạy thật.
- Không kết luận thay người các mục cần demo, đo hoặc ký: Entry Criteria, UX/UI, hiệu năng, UAT, sign-off, waiver, theo dõi sau Go-live. Các mục này nằm ở phần "Việc cần người kiểm".
- Chỉ đối chiếu với BR/AC có trong BRD/PRD; hành vi BRD không nói tới ghi CR hoặc Need Clarification.
- Chất lượng kết luận phụ thuộc độ rõ của AC.

## Cấu trúc

```text
nqdev-brd-acceptance-review/
├── SKILL.md
├── README.md
├── EXAMPLES.md
├── CHANGELOG.md
└── references/
    ├── criteria-v3.md        # toàn văn bộ tiêu chí v3.0
    ├── agent-scope.md        # agent kiểm được / cần người kiểm
    ├── static-probes.md      # P1–P8: dấu hiệu tìm trong code
    └── report-template.md    # khung báo cáo
```
