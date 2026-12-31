# Giới thiệu các skill của plugin `nqdev`, `vhs`, `quyit` và `design`

> Cập nhật: 2026-12-31 · Plugin `nqdev` v3.21.0 (16 skill) · Plugin `vhs` v1.0.2 (2 skill) · Plugin `quyit` v1.5.0 (3 skill) · Plugin `design` v1.1.0 (2 skill)\
> Dành cho người dùng mới cài plugin và muốn biết **nên dùng skill nào, vào lúc nào, nhận lại thứ gì**. Cách cài: [Hướng dẫn cài đặt và sử dụng](huong-dan-cai-dat-va-su-dung.md).

## 1. Cách đọc trang này

- Mục 2 giúp chọn skill theo tình huống. Mục 3 nói các skill nối nhau thế nào. Mục 4 đến 7 mô tả từng skill.
- Gọi skill bằng tên đầy đủ có tiền tố plugin: `/nqdev:<tên-skill>`, `/vhs:<tên-skill>`, `/quyit:<tên-skill>` hoặc `/design:<tên-skill>`.
- Trên Claude Code, gõ tên skill có tham số thì ô gợi ý hiện luôn danh sách tham số và flag (giá trị cần điền viết HOA, vd `--base=BRANCH`).
- Phần lớn skill còn **tự kích hoạt** khi yêu cầu của bạn khớp mô tả. Nhiều khi chỉ cần nói việc cần làm.
- Mọi skill đều **không tự commit, push hay chạy lệnh ghi vào database**. Kết quả là văn bản, file tài liệu, hoặc code để bạn xem lại.
- Chỗ nguồn không nói rõ, skill ghi `[cần xác nhận: ...]` thay vì tự bịa. Đó là chủ ý.

## 2. Chọn skill theo tình huống

| Tôi đang muốn… | Dùng skill |
|---|---|
| Biến ý tưởng, ghi chú họp, yêu cầu khách hàng thành tài liệu yêu cầu | [`nqdev-brd-prd-writer`](#nqdev-brd-prd-writer) |
| Biết một việc mất bao lâu, cần mấy người, nên làm gì trước | [`nqdev-requirement-estimator`](#nqdev-requirement-estimator) |
| Dựng thử giao diện màn hình, bấm được | [`nqdev-design-to-artifact`](#nqdev-design-to-artifact) |
| Thiết lập repo mới để AI làm đúng quy tắc của đội | [`nqdev-init-agents`](#nqdev-init-agents) |
| Lập kế hoạch trước khi code, hoặc ghi lại việc vừa làm | [`nqdev-write-plan`](#nqdev-write-plan) |
| Đi trọn một tính năng, bug hoặc đợt release, duyệt từng bước | [`nqdev-task-flow`](#nqdev-task-flow) |
| Code một tính năng theo plan đã duyệt | [`nqdev-feature-implementer`](#nqdev-feature-implementer) |
| Sửa một bug đã có thông báo lỗi hoặc stack trace | [`nqdev-bug-fixer`](#nqdev-bug-fixer) |
| Có kịch bản kiểm thử thủ công cho QA từ BRD | [`nqdev-test-case-writer`](#nqdev-test-case-writer) |
| Có unit test, integration test tự động cho code sẵn có | [`nqdev-unit-test-generator`](#nqdev-unit-test-generator) |
| Soát thay đổi trước khi merge | [`nqdev-code-review`](#nqdev-code-review) |
| Đăng finding review lên PR hoặc sửa theo kết quả review | [`nqdev-review-apply`](#nqdev-review-apply) |
| Nghiệm thu code đã giao cho người khác làm, xem đã khớp BRD/PRD chưa | [`nqdev-brd-acceptance-review`](#nqdev-brd-acceptance-review) |
| Soạn commit message hoặc mô tả merge request | [`nqdev-merge-request-writer`](#nqdev-merge-request-writer) |
| Chuẩn bị release note và checklist deploy | [`nqdev-release-note-writer`](#nqdev-release-note-writer) |
| Ghi lại một luồng nghiệp vụ của ứng dụng có sẵn cho PM/BA/QA | [`nqdev-business-flow-extractor`](#nqdev-business-flow-extractor) |
| Tinh chỉnh một prompt thô trước khi chạy | [`trietnm-prompt-tuner`](#trietnm-prompt-tuner) |
| Viết hướng dẫn sử dụng phần mềm cho người dùng cuối | [`trietnm-user-doc-writer`](#trietnm-user-doc-writer) |
| Xuất một file Markdown ra PDF A4 | [`quyit-md-to-pdf`](#quyit-md-to-pdf) |
| Giao một plan đã duyệt cho lệnh `/goal` chạy đến hết | [`quyit-plan-to-goal`](#quyit-plan-to-goal) |
| Xem project đã dùng bao nhiêu token, mở session mới tốn bao nhiêu, ước tính chi phí | [`quyit-token-insight`](#quyit-token-insight) |
| Dựng prototype theo phong cách admin dashboard colorlib-adminator | [`nqdev-theme-colorlib-adminator`](#nqdev-theme-colorlib-adminator) |
| Dựng prototype theo phong cách site marketing vihat-mkt-an-sms | [`nqdev-theme-vihat-mkt-an-sms`](#nqdev-theme-vihat-mkt-an-sms) |

Việc nhỏ một bước (đổi text, thêm log, đổi tên biến): làm trực tiếp, không cần qua skill nào.

## 3. Các skill nối nhau thế nào

Các skill của `nqdev` không gọi nhau tự động. Chúng nối với nhau qua **file và mã trong repo của bạn**:

| Thứ dùng chung | Do skill nào tạo | Skill nào đọc lại |
|---|---|---|
| `docs/brd/<module>.md`, mã `BR-`, `AC-`, `UC-` | `nqdev-brd-prd-writer` | estimate, thiết kế, code, review, nghiệm thu, test case, MR, release note |
| `plans/<stt>-<YYYY-MM-DD>-<slug>.md` | `nqdev-write-plan` | code, review, MR, release note |
| `.claude/rules/code-rules.md`, `CLAUDE.md` | `nqdev-init-agents` | mọi skill ở giai đoạn code, review, deploy |
| `docs/business-flows/<slug>.md` | `nqdev-business-flow-extractor` | `nqdev-test-case-writer` và người đọc PM/BA/QA |

Chuỗi điển hình cho một tính năng mới: BRD → estimate → thiết kế → plan → code → review → MR → release note.

`nqdev-task-flow` dẫn bạn đi hết chuỗi này, mỗi lượt một bước. Bản đồ đầy đủ các giai đoạn: [nqdev/README.md](../../nqdev/README.md#skills-16).

## 4. Skill của plugin `nqdev`

### Thu thập yêu cầu và ước lượng

#### `nqdev-brd-prd-writer`

- **Dùng khi:** có ý tưởng, ghi chú họp hoặc yêu cầu khách hàng cần thành BRD; cập nhật một BRD đã có.
- **Không dùng khi:** muốn dựng yêu cầu ngược từ source code (dùng `nqdev-business-flow-extractor`), hoặc cần ước lượng (dùng `nqdev-requirement-estimator`).
- **Gọi:** `/nqdev:nqdev-brd-prd-writer`, hoặc nói "viết BRD cho module billing từ ghi chú họp này". Thêm cờ `--erd` khi cần tài liệu kiến trúc database.
- **Vào:** tên module và nguồn nghiệp vụ. Với `--erd`: BRD của module đã có sẵn trong `docs/brd/`.
- **Ra:** file `docs/brd/<module>.md` theo khuôn của repo, có mã `BR-/AC-/UC-<MODULE>-<số>`. PRD ở `docs/prd/` chỉ viết khi bạn yêu cầu rõ. Với `--erd`: thêm `docs/brd/<module>.erd.md` (thực thể, cột, quan hệ, index, sơ đồ Mermaid), mỗi thành phần trỏ về BR và BRD không bị sửa.
- **Lưu ý:**
  - Mỗi module một file. Mã đã phát hành không đổi và không dùng lại.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-brd-prd-writer/README.md), [EXAMPLES](../../nqdev/skills/nqdev-brd-prd-writer/EXAMPLES.md).

#### `nqdev-requirement-estimator`

- **Dùng khi:** hỏi "mất bao lâu", "cần mấy người", "nên làm gì trước", hoặc cần rà soát phạm vi.
- **Không dùng khi:** cần viết hay sửa BRD/PRD (dùng `nqdev-brd-prd-writer`), cần plan thực thi hoặc code.
- **Gọi:** `/nqdev:nqdev-requirement-estimator <file spec/BRD hoặc mô tả yêu cầu>`
- **Vào:** mô tả, spec, hoặc BRD/PRD.
- **Ra:** giả định, bảng module (khoảng giờ theo các cột AI | DEV review | Tổng DEV | Fix bug | Testing | Tổng), phase MVP, tổng, rủi ro, tối đa 5 câu hỏi cần làm rõ, phần loại trừ. Kết quả trả trong chat.
- **Lưu ý:**
  - Mô hình là AI làm, QA Agent kiểm tra, DEV review.
  - Tuỳ chọn khi yêu cầu: mức thấp của khoảng, đơn vị MD, ghi ra Google Sheet (luôn cho xem bản nháp, chờ duyệt rồi mới ghi).
  - Nguồn mơ hồ vẫn estimate với khoảng rộng kèm giả định, không chờ trả lời.
  - Không ghi file vào `docs/brd`, `docs/prd`; chỉ ghi Google Sheet khi user yêu cầu và đã duyệt.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-requirement-estimator/README.md).

### Thiết kế và thiết lập

#### `nqdev-design-to-artifact`

- **Dùng khi:** cần thiết kế màn hình UI và dựng trang bấm thử được để cho khách hoặc đội xem.
- **Chỉ chạy khi bạn gọi rõ**, vì có ghi file và có thể publish.
- **Gọi:** `/nqdev:nqdev-design-to-artifact <mô tả màn hình> [--themes=<tên>] [--check] [--publish] [--help]`
- **Vào:** mô tả màn hình, và UC/AC trong `docs/brd/` nếu có.
- **Ra:** nguồn thiết kế trong `docs/prototype/_gen/`, màn dựng sẵn trong `docs/prototype/project/`, kèm bộ quy ước giao diện.
- **Lưu ý:**
  - Mặc định dừng ở local. Chỉ khi có `--publish` mới đưa lên Artifact.
  - Mỗi màn ghi `<!--traces: UC-..., AC-...-->` để truy vết về BRD. `--check` báo màn thiếu hoặc lệch mã.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-design-to-artifact/README.md), [EXAMPLES](../../nqdev/skills/nqdev-design-to-artifact/EXAMPLES.md).

#### `nqdev-init-agents`

- **Dùng khi:** bắt đầu một repo và muốn AI làm theo quy tắc của đội ("init agents", "tạo CLAUDE.md", "setup rule cho AI").
- **Không dùng khi:** chỉ cần một `CLAUDE.md` tóm tắt codebase kiểu lệnh `/init` có sẵn, hoặc đang làm tính năng (dùng `nqdev-task-flow`).
- **Gọi:** `/nqdev:nqdev-init-agents [--sub-claude|--hierarchical-claude|--no-hierarchical-claude] [--claude-depth=N] [--claude-dirs=a,b] [--rtk|--no-rtk] [--opencode]`
- **Vào:** dự án đang mở, skill tự phân tích.
- **Ra:** `CLAUDE.md`, `.claudeignore`, `.claude/rules/code-rules.md` (quy tắc về database, git, workflow, comment, testing), thư mục `draft/` và `plans/` (plan viết theo `/nqdev:nqdev-write-plan`), dòng `.vscode/` trong `.gitignore` gốc. Tuỳ chọn thêm `CLAUDE.md` theo từng lớp (`--claude-depth` 1-15, mặc định 2), `.rtk/` (kèm `.rtk/.rtk-usage.md`), `.opencode/` và `.env`.
- **Lưu ý:**
  - Không bao giờ ghi đè file đã có.
  - Label comment của dev đọc từ `.claude/dev.local.json` hoặc `.claude/dev.local.jsonc`; chưa có thì skill hỏi một lần rồi lưu vào `.claude/dev.local.jsonc` (không commit). File mới có thêm khối `git` (`username`, `base_url`, `default_branch`, `feature_branch_prefix`) để mỗi dev tự điền; không ghi token vào đây.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-init-agents/README.md).

### Lập kế hoạch và điều phối

#### `nqdev-write-plan`

- **Dùng khi:** "viết execution plan", "lên kế hoạch rồi ghi vào plans", "cập nhật trạng thái plan", "log công việc vừa làm".
- **Không dùng khi:** chỉ bàn kế hoạch trong chat, viết BRD/PRD hoặc estimate.
- **Gọi:** `/nqdev:nqdev-write-plan`, hoặc nói yêu cầu bằng lời.
- **Vào:** mô tả công việc, sắp làm hoặc vừa làm.
- **Ra:** file `plans/<stt>-<YYYY-MM-DD>-<slug>.md` có ước lượng giờ (tách phần AI và phần DEV) và bảng Tiến độ ghi mốc bắt đầu/kết thúc từng bước, kèm thời gian DEV review. Plan lớn có thêm file giao việc `.claude/assign-tasks/<tên plan>.jsonl`.
- **Lưu ý:**
  - Chỉ ghi file khi bạn đồng ý hoặc quy trình yêu cầu. Không tự commit file plan.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-write-plan/README.md).

#### `nqdev-task-flow`

- **Dùng khi:** muốn đi trọn một việc theo workflow có duyệt từng bước: "tạo tính năng …", "sửa lỗi …", "chuẩn bị release", "khởi tạo dự án".
- **Không dùng khi:** việc nhỏ một bước, hoặc chỉ hỏi thông tin.
- **Gọi:** `/nqdev:nqdev-task-flow <feature|bugfix|init|release> [mô tả] [--from=<bước>] [--no-push]`
- **Khi chỉ nói yêu cầu:** skill tự nạp nhưng **hỏi trước** bạn muốn chạy workflow hay làm trực tiếp.
- **Vào:** yêu cầu, thông báo lỗi, hoặc khoảng phát hành, tuỳ chế độ.
- **Ra:** báo cáo tiến độ từng lượt. Chế độ `feature` đi qua: BRD → estimate → thiết kế UI (tuỳ chọn) → plan → code → test → review → MR → chốt. 3 chế độ còn lại là `bugfix`, `init`, `release`.
- **Lưu ý:**
  - Mỗi lượt chạy **đúng một bước rồi dừng chờ duyệt**.
  - Plan phải `status: approved` mới tới bước code.
  - Ở bước sửa code và bước commit, skill đưa đúng lệnh để bạn tự gõ.
  - Plan lớn chạy bước code theo lô, tối đa 3 bước một lô, cần tool có subagent.
  - Chưa nối `nqdev-write-plan`, `nqdev-test-case-writer`, `nqdev-unit-test-generator` vào các bước plan và test.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-task-flow/README.md).

### Code và test

#### `nqdev-feature-implementer`

- **Dùng khi:** đã có plan (hoặc mô tả rõ) và muốn code tính năng theo plan và BRD.
- **Chỉ chạy khi bạn gọi rõ**, vì sửa code.
- **Không dùng khi:** sửa bug (dùng `nqdev-bug-fixer`), review, hoặc lập plan.
- **Gọi:** `/nqdev:nqdev-feature-implementer plans/<file>.md [--brd=<MODULE>] [--scope=<mã BR>] [--dry-run]`
- **Vào:** plan và BRD.
- **Ra:** code kèm test, và bảng truy vết `Mã BR/AC | Màn | File thay đổi | Test kiểm | Trạng thái`.
- **Lưu ý:**
  - Làm đúng phạm vi BR. Yêu cầu mơ hồ thì dừng và hỏi, không tự chọn.
  - Không tự commit, push, không chạy lệnh thay đổi database.
  - `--dry-run` chỉ trình bày danh sách file sẽ đổi.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-feature-implementer/README.md).

#### `nqdev-bug-fixer`

- **Dùng khi:** có thông báo lỗi, stack trace, log hoặc mô tả "mong đợi gì, thực tế ra gì".
- **Chỉ chạy khi bạn gọi rõ**, vì sửa code.
- **Không dùng khi:** thêm tính năng (dùng `nqdev-feature-implementer`) hoặc chỉ review.
- **Gọi:** `/nqdev:nqdev-bug-fixer "<thông báo lỗi hoặc mô tả>" [--brd=<MODULE>] [--diagnose-only]`
- **Vào:** triệu chứng của bug.
- **Ra:** triệu chứng, nguyên nhân gốc (kèm `file:line` và bằng chứng), cách sửa, test chống tái phát, phạm vi ảnh hưởng.
- **Lưu ý:**
  - Không sửa khi chưa kiểm chứng được nguyên nhân gốc. Không sửa test cho khớp code sai.
  - `--diagnose-only` dừng sau khi tìm nguyên nhân, không ghi file.
  - Mỗi lần một bug.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-bug-fixer/README.md).

#### `nqdev-test-case-writer`

- **Dùng khi:** QA cần test case thủ công từ BRD hoặc từ tài liệu luồng nghiệp vụ ("viết test case cho module billing").
- **Không dùng khi:** cần code test tự động (dùng `nqdev-unit-test-generator`), hoặc viết, sửa BRD.
- **Gọi:** `/nqdev:nqdev-test-case-writer <module hoặc đường dẫn BRD> [--scope=<mã BR,...>] [--type=<loại>]`
- **Vào:** `docs/brd/<module>.md`, hoặc `docs/business-flows/<slug>.md`.
- **Ra:** bảng test case mã `TC-<MODULE>-<số>`, mỗi test ghi mã AC/BR nó kiểm, ma trận phủ AC, danh sách AC chưa phủ.
- **Lưu ý:**
  - Chỉ đọc, kết quả trả trong chat.
  - Kết quả mong đợi lấy đúng từ phần "Thì" của AC, không tự nghĩ ra giá trị.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-test-case-writer/README.md).

#### `nqdev-unit-test-generator`

- **Dùng khi:** cần viết unit test hoặc integration test cho code có sẵn ("viết test cho hàm này", "bổ sung test").
- **Chỉ chạy khi bạn gọi rõ.**
- **Không dùng khi:** cần test case thủ công cho QA (dùng `nqdev-test-case-writer`) hoặc sửa bug mà test phát hiện (dùng `nqdev-bug-fixer`).
- **Gọi:** `/nqdev:nqdev-unit-test-generator <file | class | hàm | thư mục> [--type=unit|integration] [--brd=<MODULE>] [--plan-only]`
- **Vào:** code mục tiêu.
- **Ra:** file test theo đúng framework và quy ước test của repo, kèm bảng phủ, kết quả chạy, danh sách nghi bug.
- **Lưu ý:**
  - Chỉ ghi file test và file hỗ trợ test, không sửa code ứng dụng.
  - Code có vẻ sai thì test viết theo hành vi đúng và để thất bại, rồi báo nghi bug.
  - `--plan-only` chỉ liệt kê các ca sẽ viết.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-unit-test-generator/README.md).

### Review và phát hành

#### `nqdev-code-review`

- **Dùng khi:** "review giúp đoạn này", "kiểm tra trước khi merge", "code này ổn chưa", review MR/PR theo số PR hoặc tên branch.
- **Không dùng khi:** muốn sửa code (dùng `nqdev-feature-implementer` hoặc `nqdev-bug-fixer`), nghiệm thu tính năng theo BRD/PRD (dùng `nqdev-brd-acceptance-review`), hoặc rà soát skill/prompt.
- **Gọi:** `/nqdev:nqdev-code-review <file | thư mục | dán diff | số PR | branch> [--focus=<trục>] [--brd=<MODULE>] [--effort=<mức>] [--max-findings=<n|all>]`
- **Vào:** diff hoặc danh sách file, số PR, hoặc tên branch.
- **Ra:** kết luận (`Đạt` / `Đạt sau khi sửa mức Chặn` / `Chưa đạt`), bảng vấn đề theo mức Chặn, Cao, Trung bình, Gợi ý (tối đa `n` dòng nếu có `--max-findings`), đối chiếu AC nếu có BRD, tối đa 5 câu hỏi cho tác giả.
- **Lưu ý:**
  - Soát 4 trục: đúng đắn, bảo mật, hiệu năng, quy tắc và yêu cầu.
  - `--effort` nhận `low|medium|high|xhigh|max` (mặc định `medium`); `--max-findings` mặc định `all`.
  - Chỉ đọc. Mỗi vấn đề có `file:line` làm bằng chứng.
  - Không chạy test hay ứng dụng.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-code-review/README.md).

#### `nqdev-review-apply`

- **Dùng khi:** đã có bảng vấn đề của `nqdev-code-review` và muốn đăng finding lên PR hoặc sửa theo finding: "đăng finding lên PR", "sửa theo kết quả review".
- **Không dùng khi:** chưa review (chạy `nqdev-code-review` trước), sửa bug từ đầu (dùng `nqdev-bug-fixer`), hoặc code một tính năng (dùng `nqdev-feature-implementer`).
- **Gọi:** `/nqdev:nqdev-review-apply --comment --pr=<n> [--only=<mức>] [--ids=<#,#>]` hoặc `/nqdev:nqdev-review-apply --fix [--only=<mức>] [--ids=<#,#>]`
- **Vào:** bảng vấn đề của `nqdev-code-review` (trong phiên hoặc dán vào) và ít nhất một cờ hành động.
- **Ra:** kế hoạch để bạn xác nhận, sau đó báo từng dòng `posted` / `fixed` / `skipped (lý do)` và danh sách file đã đổi.
- **Lưu ý:**
  - Chỉ chạy khi gọi rõ. Luôn chờ bạn xác nhận trước khi ghi.
  - `--only` mặc định `Chặn,Cao`; `--ids` ghi đè `--only`. Bỏ qua dòng `[cần xác nhận: ...]` hoặc không có `file:line`.
  - `--comment` cần `gh` đã đăng nhập; không có thì in comment ra chat, không đăng gì.
  - Không tự commit, push hay chạy lệnh DB. Sửa xong bạn tự xem `git diff`, chạy test và commit.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-review-apply/README.md).

#### `nqdev-brd-acceptance-review`

- **Dùng khi:** dev hoặc agent khác vừa làm xong một module, cần biết code đã đúng và đủ BRD/PRD chưa trước UAT: "review theo BRD", "code đã khớp BRD chưa"; hoặc re-review sau khi dev sửa finding.
- **Không dùng khi:** chỉ cần soát chất lượng diff trước khi merge (dùng `nqdev-code-review`), viết test case (dùng `nqdev-test-case-writer`), hoặc chưa có BRD (viết trước bằng `nqdev-brd-prd-writer`).
- **Gọi:** `/nqdev:nqdev-brd-acceptance-review <module> [--base=<nhánh>] [--paths=<thư mục>] [--prd=<file>] [--rereview=<báo cáo cũ>]`
- **Vào:** `docs/brd/<module>.md` (bắt buộc), PRD nếu có, phạm vi code.
- **Ra:** file `docs/brd-review/<YYYY-MM-DD>-<module>.md` gồm Tổng quan, Traceability (BR/AC, R01–R17, probes P1–P8), Findings có severity và SLA, Kết luận, Việc cần người kiểm.
- **Lưu ý:**
  - Theo bộ tiêu chí "Review dự án theo BRD v3.0". Chỉ đọc code, chỉ ghi file báo cáo.
  - Probe là dấu hiệu từ code, không thay việc chạy thử. Entry Criteria, UX, hiệu năng, UAT, sign-off luôn để người kiểm.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-brd-acceptance-review/README.md), [ví dụ](../../nqdev/skills/nqdev-brd-acceptance-review/EXAMPLES.md).

#### `nqdev-merge-request-writer`

- **Dùng khi:** "soạn commit message", "viết mô tả merge request", "tóm tắt thay đổi để tạo PR".
- **Không dùng khi:** muốn review code (dùng `nqdev-code-review`) hoặc viết release note (dùng `nqdev-release-note-writer`).
- **Gọi:** `/nqdev:nqdev-merge-request-writer <commit|mr> [--base=<nhánh>] [--brd=<MODULE>] [--plan=<file>]`
- **Vào:** diff và lịch sử commit, đọc bằng lệnh git chỉ đọc.
- **Ra:** văn bản trong khối code để chép nguyên văn, theo template và kiểu commit của repo, kèm mã BR/AC và cách kiểm thử.
- **Lưu ý:**
  - Chỉ soạn văn bản. Commit, push và tạo MR do bạn làm.
  - Không truyền `--base` thì dùng `git.default_branch` (file cũ: `git.base_dev_branch`) trong `.claude/dev.local.json` hoặc `.claude/dev.local.jsonc` nếu nhánh đó tồn tại, không thì dò nhánh mặc định của repo.
  - Chỉ mô tả điều có trong diff, không ghi "đã test" khi không có bằng chứng.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-merge-request-writer/README.md).

#### `nqdev-release-note-writer`

- **Dùng khi:** "soạn release note", "chuẩn bị checklist deploy", "bản này có gì thay đổi".
- **Không dùng khi:** viết mô tả MR (dùng `nqdev-merge-request-writer`) hoặc nhật ký công việc (dùng `nqdev-write-plan`).
- **Gọi:** `/nqdev:nqdev-release-note-writer [--from=<mốc>] [--to=<mốc>] [--version=<số>] [--audience=internal|customer] [--no-checklist]`
- **Vào:** commit, `plans/`, mã BR giữa 2 mốc.
- **Ra:** release note chia nhóm (phá tương thích, tính năng mới, cải tiến, sửa lỗi, bảo mật…) và checklist deploy gồm trước deploy, deploy, kiểm tra sau deploy, rollback.
- **Lưu ý:**
  - Chỉ đọc. Không tag, push hay deploy. Không tự tăng số phiên bản.
  - Migration không lùi được thì ghi rõ là không lùi được bằng cách hạ phiên bản code.
  - Bản `customer` dùng ngôn ngữ nghiệp vụ, không có chi tiết nội bộ.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-release-note-writer/README.md).

#### `nqdev-business-flow-extractor`

- **Dùng khi:** cần ghi lại hoặc reverse engineer luồng nghiệp vụ của một tính năng từ source ("trích xuất luồng nghiệp vụ", "BA cần hiểu luồng này").
- **Không dùng khi:** viết BRD từ ý tưởng, ghi chú họp hay yêu cầu khách hàng (dùng `nqdev-brd-prd-writer`).
- **Gọi:** `/nqdev:nqdev-business-flow-extractor <tính năng | entry point> [--out=<thư mục>] [--depth=service|data|external]`
- **Vào:** tên tính năng hoặc entry point (màn hình, endpoint, job, consumer…).
- **Ra:** tài liệu `docs/business-flows/<slug>.md` bằng ngôn ngữ nghiệp vụ. Gồm sơ đồ Mermaid, luồng chính, luồng thay thế, luồng lỗi, mục cho QA/QC, phụ lục `file:line`.
- **Lưu ý:**
  - Mỗi lần một luồng.
  - Chỉ đọc source, chỉ ghi file tài liệu.
  - Không chạy ứng dụng nên không xác minh được hành vi lúc chạy thật.
  - Tài liệu riêng: [README](../../nqdev/skills/nqdev-business-flow-extractor/README.md).

## 5. Skill của plugin `vhs`

Plugin `vhs` (ViHAT) cài độc lập với `nqdev`, tên skill giữ nguyên bản gốc: `claude plugin install vhs@nqdev-marketplace`. Chi tiết: [vhs/README.md](../../vhs/README.md).

#### `trietnm-prompt-tuner`

- **Dùng khi:** muốn hỏi "prompt này ok chưa", cần refine hoặc tối ưu một prompt thô.
- **Gọi:** `/vhs:trietnm-prompt-tuner <prompt thô>`
- **Vào:** prompt thô.
- **Ra:** 3 phần:
  - Lĩnh vực nhận diện được: `code`, `analyze`, `debug`, `review`, `architecture`, `data`, `devops`, `test`, `docs`, `general`.
  - Danh sách điểm thiếu của prompt gốc.
  - Prompt đã viết lại theo mẫu của lĩnh vực, với context lấy từ workspace.
- **Lưu ý:**
  - Luôn dừng chờ bạn chọn: chạy luôn, chỉnh lại, huỷ, hoặc lưu ra file. Không tự chạy prompt đã refine.
  - Lĩnh vực mơ hồ thì hỏi trước khi refine.
  - Tài liệu riêng: [README](../../vhs/skills/trietnm-prompt-tuner/README.md).

#### `trietnm-user-doc-writer`

- **Dùng khi:** cần viết tài liệu hướng dẫn sử dụng (HDSD, user guide) cho người dùng cuối từ source code của phần mềm.
- **Gọi:** `/vhs:trietnm-user-doc-writer help | plan | full | module <tên>`. Không truyền tham số thì skill in phần hướng dẫn rồi hỏi bạn chọn chế độ.
- **Vào:** source code của dự án đang mở.
- **Ra:** thư mục `docs/user-guide/` gồm:
  - Mục lục, và mỗi module một file (có bước thao tác, ví dụ minh hoạ, vị trí gợi ý chèn ảnh).
  - `_style-guide.md`: quy ước format và bảng thuật ngữ.
  - `DOC-PLAN.md`: kế hoạch và nhật ký các đợt viết.
- **Lưu ý:**
  - `plan` khảo sát và lập kế hoạch. `full` viết toàn bộ. `module <tên>` viết một module.
  - Mỗi đợt viết đọc lại style guide và kế hoạch để các đợt nối nhau nhất quán.
  - Ảnh chụp màn hình do bạn bổ sung theo chỗ gợi ý.
  - Tài liệu riêng: [README](../../vhs/skills/trietnm-user-doc-writer/README.md).

## 6. Skill của plugin `quyit`

Plugin `quyit` (QuyIT) cài độc lập với `nqdev`: `claude plugin install quyit@nqdev-marketplace`. Chi tiết: [quyit/README.md](../../quyit/README.md).

#### `quyit-md-to-pdf`

- **Dùng khi:** cần xuất một file Markdown ra PDF ("xuất PDF từ markdown", "md to pdf", "in tài liệu markdown ra PDF").
- **Không dùng khi:** muốn sửa nội dung Markdown, viết tài liệu, hoặc chuyển sang định dạng khác (docx, html).
- **Gọi:** `/quyit:quyit-md-to-pdf <file.md> [file.pdf]`
- **Vào:** file `.md` (bắt buộc), đường dẫn `.pdf` đích (tuỳ chọn, mặc định cùng thư mục và cùng tên).
- **Ra:** file PDF A4. Đề mục và câu dẫn luôn cùng trang với nội dung ngay sau; bảng, code, khung ảnh không bị cắt giữa trang.
- **Lưu ý:**
  - Cần Python 3 và một trình duyệt Edge, Chrome hoặc Chromium (chạy headless); không cần pandoc.
  - Chỉ chạy khi bạn gọi rõ, vì skill ghi file PDF và chạy trình duyệt. PDF đích đã có mà không do skill tạo thì hỏi trước khi ghi đè.

#### `quyit-plan-to-goal`

- **Dùng khi:** muốn giao một plan đã duyệt cho lệnh `/goal` chạy đến hết ("giao plan cho goal", "chạy plan bằng /goal", "tạo lệnh goal cho plan").
- **Không dùng khi:** viết hoặc cập nhật plan (dùng `nqdev-write-plan`), muốn duyệt từng bước (dùng `nqdev-task-flow`).
- **Gọi:** `/quyit:quyit-plan-to-goal [plans/<file>.md] [--run]`. Không truyền plan thì skill liệt kê plan `approved`/`in_progress` để bạn chọn. Chỉ chạy khi bạn gọi rõ.
- **Vào:** một plan trong `plans/` do `nqdev-write-plan` tạo.
- **Ra:** mặc định là một khối lệnh `/goal` theo mẫu cố định để bạn tự dán và chạy. Có `--run` thì skill kiểm tra plan xong thực hiện plan ngay trong phiên hiện tại theo nội dung mẫu.
- **Lưu ý:**
  - Chế độ mặc định chỉ đọc: không sửa plan, không ghi file, không tự gọi `/goal`.
  - `--run` sửa file theo plan. Không gọi `/goal` thật nên không có Stop hook giữ phiên; dừng giữa chừng thì gọi lại với `--run`.
  - Plan `planning` thì hỏi bạn đã duyệt chưa; `completed`, `blocked`, `paused` thì dừng và báo lý do.
  - Cần công cụ đang dùng có sẵn lệnh `/goal`.
  - Sau khi dán lệnh: gõ `/goal` để xem điều kiện, thời gian, số lượt, số token và lý do goal chưa đạt; gõ `/goal clear` để hủy.

#### `quyit-token-insight`

- **Dùng khi:** muốn biết project đã dùng token hiệu quả đến đâu, mở session mới hoặc đổi tài khoản giữa session tốn bao nhiêu token ("báo cáo token", "token của project này").
- **Không dùng khi:** cần xem hoá đơn thật, gộp nhiều project, hoặc lọc theo ngày.
- **Gọi:** `/quyit:quyit-token-insight`, đứng ở thư mục gốc của project. Không có tham số. Chỉ chạy khi bạn gọi rõ.
- **Vào:** log Claude Code của project trên máy bạn.
- **Ra:** file `draft/token-report-YYYY-MM-DD.md` gồm báo cáo token và chi phí USD ước tính, kèm nhận xét ngắn và tóm tắt trong chat.
- **Lưu ý:**
  - Cần Python 3.8 trở lên; phần chi phí cần mạng tới models.dev.
  - Chi phí là quy đổi theo giá API công khai, không phải hoá đơn; model không tìm được giá thì liệt kê riêng.
  - Log chỉ đọc. Báo cáo không chứa nội dung hội thoại, email hay ID tài khoản.
  - Chỉ tính được phần log còn lại trên máy. Token mở session mới gồm cả tin nhắn đầu tiên của bạn.
  - Phần đổi tài khoản có kèm bảng đối chứng các lần mở lại session mà không đổi tài khoản. Số đo chưa đủ để kết luận đổi tài khoản làm mất cache; không thấy lần đổi nào thì báo cáo ghi "Không có dữ liệu".

## 7. Skill của plugin `design`

Plugin `design` (QuyIT) chứa các theme cho `/nqdev:nqdev-design-to-artifact`, cài độc lập: `claude plugin install design@nqdev-marketplace`. Cần cài thêm plugin `nqdev` để dựng prototype. Chi tiết: [design/README.md](../../design/README.md).

#### `nqdev-theme-colorlib-adminator`

- **Dùng khi:** dựng prototype theo phong cách admin dashboard `colorlib-adminator` ("dùng theme colorlib-adminator", "design theo phong cách adminator").
- **Gọi:** `/nqdev:nqdev-design-to-artifact --themes=colorlib-adminator`, hoặc gọi thẳng `/design:nqdev-theme-colorlib-adminator` để lưu theme cho bộ prototype.
- **Ra:** design token cho chế độ sáng và tối (xanh dương #2563eb, nền slate, font Inter + Inter Tight + JetBrains Mono), quy chuẩn component (sidebar, topbar, KPI card, bảng, form, alert, modal) và mẫu `.theme.json`.

#### `nqdev-theme-vihat-mkt-an-sms`

- **Dùng khi:** dựng prototype theo phong cách site marketing `vihat-mkt-an-sms` ("dùng theme vihat-mkt-an-sms", "design theo phong cách vihat-mkt-an-sms").
- **Gọi:** `/nqdev:nqdev-design-to-artifact --themes=vihat-mkt-an-sms`, hoặc gọi thẳng `/design:nqdev-theme-vihat-mkt-an-sms`.
- **Ra:** design token (xanh lá + navy, font Be Vietnam Pro, bo góc, khoảng cách, chuyển động), quy chuẩn component và mẫu `.theme.json` trích từ site gốc.

Lưu ý chung: gọi thẳng skill theme chỉ ghi `docs/prototype/.theme.json` khi dự án đã có `docs/prototype/`, và không ghi đè theme khác đang lưu.

## 8. Tài liệu liên quan

- [nqdev/README.md](../../nqdev/README.md): bảng skill, phiên bản, slash command, lịch sử thay đổi
- [vhs/README.md](../../vhs/README.md): plugin `vhs`
- [quyit/README.md](../../quyit/README.md): plugin `quyit`
- [design/README.md](../../design/README.md): plugin `design`
- [Hướng dẫn cài đặt và sử dụng](huong-dan-cai-dat-va-su-dung.md): cài, cập nhật, workflow dựng sẵn, slash command, biến môi trường Jira
