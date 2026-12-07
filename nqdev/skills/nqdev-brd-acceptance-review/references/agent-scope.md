# Agent scope: what it can check, what needs a human

The agent only reads code and documents; it does not run the application. The table splits each item of [criteria-v3.md](criteria-v3.md) into:

- **Agent**: concludable from code + documents; record the result per scale 7.1.
- **Partial**: the agent checks the readable part; the rest goes into the report's *Việc cần người kiểm* section.
- **Human**: the agent does not conclude; it only lists the item for a human, with hints on what to check.

## Criteria R01–R17

| Code | Scope | What the agent checks | Left for a human |
|---|---|---|---|
| R01 Truy xuất BRD | Agent | Each BR/AC has an implementation (file/function/endpoint/screen); new code not belonging to any BR | |
| R02 Phạm vi | Agent | In-scope BRs without code (missing); code doing extra beyond the BRD (record CR) | |
| R03 Mục tiêu nghiệp vụ | Partial | Whether the flow serves the goal stated in the BRD | Confirm via demo with PO/BA |
| R04 Luồng nghiệp vụ | Agent | Main, alternate and exception flows in code vs. UC/AC | |
| R05 Business rules | Agent | Formulas, conditions, state transitions, processing order, SLA constants | Reconcile with real figures if formulas depend on data |
| R06 Phân quyền | Agent | Role/permission checks in controller/service, data filtered by owner/unit | Real tests per role |
| R07 Dữ liệu | Agent | Input validation, schema constraints, data types, transactions | |
| R08 Dữ liệu lịch sử | Partial | Migration present; new fields have default/nullable; code handles old records missing fields; rollback script present | Run migration on a real backup, measure time, reconcile old reports, rollback data plan |
| R09 Báo cáo/thông báo | Partial | Content, conditions and send timing in code | Check exported files, content actually received |
| R10 Tích hợp/API | Agent | Contract (route, DTO, error codes), auth, error/timeout handling, retry, idempotency | Integration tests with the real system |
| R11 UX/UI | Human | | Demo + UI checklist; the agent only notes error messages/labels contradicting the BRD |
| R12 Phi chức năng | Human | Only note clear signals (N+1, loading whole tables, missing pagination) | Perf, device, browser tests |
| R13 Bảo mật & privacy | Partial | Static checklist 4.2: authn, authz/IDOR, validate/escape, logging sensitive data, audit log, rate limit | Pentest, real bypass tests |
| R14 Chất lượng kỹ thuật | Agent | Unit/integration tests for ACs; logging; CI config runs tests | Review real pipeline results |
| R15 Tài liệu | Agent | API docs, README, release notes, BRD/traceability updated for the change | |
| R16 Vận hành | Partial | New environment config declared, deploy/rollback scripts, runbook | Backup, monitoring, rollback trial |
| R17 Nghiệm thu | Human | Summarize AC results as input | UAT, known issues, sign-off |

## Beyond R01–R17

| v3.0 item | Scope | Notes |
|---|---|---|
| Entry Criteria E1–E7 (3.1) | Human | The agent only records E1 if the BRD has a version/date, E6 because the report has a Traceability table. List the rest for human confirmation |
| Code Freeze Window (3.2) | Human | No detail; only remind if the report is for an official review session |
| Per-feature checklist (5) | Agent | Use as questions when rating each feature |
| Red-flag Probes (5.1) | Partial | Static check per [static-probes.md](static-probes.md); running them for real is human work |
| Triage, park-it (6) | Partial | The agent records NC with 2 readings + impact; BA/PO decide |
| Rating scale, severity, SLA (7) | Agent | Apply as written |
| Evidence DoD (9) | Agent | Code-condensed version in SKILL.md |
| Re-review (10.1) | Agent | `--rereview` mode |
| Regression (10.2), rollback demo (10.4) | Human | List suggested regression scope by affected module |
| Sign-off, waiver, Form A/B (11) | Human | The agent only suggests Form A (Must not met) or Form B (Major remaining) in the verdict |
| Metrics (13) | Partial | The report records numbers computable within the round: coverage, defect density, NC rate, CR rate, probe signal rate |
| After Go-live (14) | Human | Not in the report, except with migrations (remind 14.2) |

## Recording results (values stay in Vietnamese)

- **Agent** criterion with enough grounds → Đạt / Đạt có điều kiện / Không đạt.
- Missing grounds in the BRD → NC. Missing grounds in code (not readable, config-dependent) → "Không kết luận được" + add to Việc cần người kiểm.
- Criterion not applicable (e.g. R10 with no API) → N/A, with reason.
- **Human** criterion → never Đạt/Không đạt; record "Cần người kiểm".
