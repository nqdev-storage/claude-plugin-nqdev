# nqdev-review-apply

Thực hiện hành động sau khi `nqdev-code-review` trả kết quả: đăng finding lên PR (`--comment`) hoặc áp dụng sửa vào working tree (`--fix`). Luôn hiển thị kế hoạch và chờ xác nhận trước khi ghi.

- **Phiên bản:** 1.0.0 · **Tác giả:** QuyIT Platform · **License:** MIT
- **Hỗ trợ:** Claude Code, OpenCode, Gemini CLI, Codex CLI, Claude.ai

## Dùng khi nào

- Đã chạy `nqdev-code-review` và muốn đăng các finding lên PR, hoặc sửa tự động các finding mức Chặn/Cao.

Không dùng để review (`nqdev-code-review`), sửa bug từ đầu (`nqdev-bug-fixer`) hay làm tính năng (`nqdev-feature-implementer`).

## Đầu vào / Đầu ra

| | |
|---|---|
| **Đầu vào** | Bảng vấn đề của `nqdev-code-review` (trong phiên hoặc dán vào) và ít nhất một cờ: `--comment` (kèm `--pr=<n>`) hoặc `--fix`. Tuỳ chọn: `--only=<mức>` (mặc định `Chặn,Cao`), `--ids=<#,#>` |
| **Đầu ra** | Kế hoạch để xác nhận, sau đó báo từng dòng `posted` / `fixed` / `skipped (lý do)` và danh sách file đã đổi |

Ví dụ:

```text
/nqdev:nqdev-review-apply --comment --pr=123
/nqdev:nqdev-review-apply --fix --only=Chặn
```

## Hành vi theo tool

- Skill có tác dụng phụ nên chỉ chạy khi gọi rõ: `disable-model-invocation: true` (Claude Code), `allow_implicit_invocation: false` trong `agents/openai.yaml` (Codex CLI, gọi bằng `$nqdev-review-apply`).
- `--comment` cần `gh` đã đăng nhập; không có thì in comment ra chat, không đăng.

## Giới hạn

- Không commit, push, tạo branch/tag; không chạy SQL (sửa liên quan DB chỉ ghi ra chat để DBA duyệt).
- Bỏ qua finding đánh dấu `[cần xác nhận]` hoặc thiếu `file:line`; bỏ qua dòng mà code đã khác với finding.
- Không chạy test: sau `--fix`, người dùng tự kiểm tra `git diff` và chạy test.

## Cấu trúc

```text
nqdev-review-apply/
├── SKILL.md
├── README.md
├── CHANGELOG.md
└── agents/
    └── openai.yaml
```
