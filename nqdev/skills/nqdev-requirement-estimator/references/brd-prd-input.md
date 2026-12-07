# Input is a BRD/PRD (from nqdev-brd-prd-writer)

Read files only, never edit. The repo's BRD template (`docs/brd/_TEMPLATE.md`) beats the bundled template; if section names differ, match by meaning.

## What to read, where

| Need | Look in (BRD) |
|---|---|
| Scope, phases | Section 1 and the "Giai đoạn" column of section 4 |
| Actors, who uses it | Section 3 |
| Estimate unit | Section 4 (BR); PRD section 5 (FR, pointing to BR) |
| Acceptance criteria | Section 7 (AC) |
| Data, PII, retention | Section 8 |
| Integration with other modules | Section 9 |
| Legacy system to compare/migrate | Section 10 |
| Volume, latency, security | Section 11 |
| Open points | Section 12 "Câu hỏi mở" (columns "Hỏi ai", "Chặn BR nào") |

Check these sections first; ask the user only what the BRD/PRD does not answer.

## Estimate rules

1. **The unit is the BR (PRD: FR).** Each estimate row lists the codes it covers, e.g. `BR-INVOICE-001, 002`. Small BRs of the same feature may be grouped into one row, but the codes must be listed. BRs with no row are listed separately at the end. BRs marked "Đã bỏ" are not estimated, only noted as skipped.
2. **Phases follow the source.** Use the "Giai đoạn" column as is. BRs without a phase are placed tentatively by priority and marked "chưa có trong nguồn". To propose something different: label it "đề xuất đổi" with a reason; never override.
3. **`[cần xác nhận]` and "Câu hỏi mở".** A blocked BR gets a wide range and the question blocking it (the `#` number in section 12). Clarifying questions come from "Câu hỏi mở" first, at most 5, prioritizing those that change the estimate most; the rest are referenced by `#` only, not rewritten. NFRs still tagged `[cần xác nhận]` (section 11) are not estimated as if settled.
4. **Integrations.** "Cần thêm" rows in section 9 are integration risks: list them under Risks and add the integration factor if the contract has no docs/test env yet.
5. **Legacy system.** If section 10 has "Giữ/Đổi" behavior with data to migrate, list it under Exclusions or estimate it separately if the source explicitly asks; never add migration on your own.

## Multiple files, multiple modules

- One BRD file per module. Read each, estimate by BR, summarize once.
- Cross-module features: the module holding the main logic is estimated in full; the other module counts only its own part (its BR points to the main module's BR code). Never count twice.
- Contracts/events between two modules recorded in section 9 of both files: count once, under the providing module.

## When sources disagree

If the BRD/PRD and the user's description differ: do not choose yourself. Record the conflict as a clarifying question, estimate tentatively per the BRD/PRD and say that choice was made.

## Do not

- Write to `docs/brd`, `docs/prd`; edit BR/AC/UC/FR codes.
- Add new requirements; raise missing ones as questions and suggest `nqdev-brd-prd-writer` update them.
- Reverse-engineer requirements from source code.
