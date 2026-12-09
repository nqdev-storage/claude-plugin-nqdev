# Export to Google Sheet

Read only when the user asks to write the estimate to a Google Sheet. Default output stays in chat. Numbers come from `baselines.md`; this file only maps them to cells.

## Flow

1. Ask for the spreadsheet link/ID and tab name if missing, and the module → person mapping for "Người thực hiện" (blank if not given).
2. Read the tab first. If the target range has data, propose writing below it or to a new tab; never overwrite existing cells without approval.
3. Show the **draft** in chat: target range, every row as it will be written (values and formulas). Stop and wait for explicit approval; silence or a vague reply is not approval.
4. Write values, then formulas, then formatting (bold, merges, frozen rows). Report the range written.
5. If a tool call fails, stop and report; do not retry with different cells on your own.

If the environment has no Google Sheets tool, say so and give the draft as a Markdown table to paste.

## Sheet layout

| Row | Content |
|---|---|
| 1 | `ESTIMATION - <project name>`, bold, merged A1:N1 |
| 2 | Empty |
| 3 | `VERSION - <version>`, bold, merged A3:N3 (ask the user; default `V<YYMMDD>01`) |
| 4 | Header, bold; C4:D4 merged as "Mô tả"; freeze rows 1–4 |
| 5 | `Total DEV + TESTING`, bold, merged A5:C5, totals in E5:L5 (see "Total row") |
| 6+ | Phase rows, group rows, detail rows (see "Rows") |

## Columns

Header suffix `(MD)` when the MD option is on, otherwise `(giờ)`.

| Col | Header | Content |
|---|---|---|
| A | Role | Business area of the module (e.g. "Common", "Quản lý tiền"), not FE/BE |
| B | Yêu cầu | Group name on group rows; empty on detail rows |
| C | Mô tả (name) | Row name |
| D | Mô tả (detail) | Short scope of the row |
| E | Research | Value, or `-` when none |
| F | Trao đổi với AI | DEV review |
| G | Thời gian Ai DEV | AI (time, after parallel steps) |
| H | Tổng thời gian DEV | `=SUM(E{r}:G{r})` |
| I | Fix bug | `=0,2*H{r}` |
| J | Testing | `=0,3*H{r}` |
| K | Thiết kế | Value, or `-` when none |
| L | Total | `=SUM(H{r}:K{r})` |
| M | Người thực hiện | Person assigned to the module |
| N | Ưu tiên thực hiện | Number: 1 = MVP, 2 = Quan trọng, 3 = Nice-to-have |
| O | Ghi chú | BR/FR codes first, then the row note: factors, work items, steps, "Công AI (tổng)" line |

- The I and J shares must match Fix bug and Testing in `baselines.md`; if those change, change these multipliers.
- Values use the unit chosen for the estimate (hours by default, MD when that option is on). A single value per cell: when the estimate is a range, ask which end to write (default: low end if that option is on, else high end).

## Rows

- **Phase row**: phase name only in A (e.g. "Phát triển hệ thống"), bold, no formulas. One per phase of the estimate.
- **Group row**: one per module; A = role, B = module name, bold; H, I, J, L carry the same formulas as detail rows (they sum to 0).
- **Detail row**: A = role, B empty, C = name, D = description, numbers and formulas as in "Columns".
- Rows that are not development work (meetings, BRD writing, design) may put fixed values in E or K and `-` in F, G; L stays `=SUM(H{r}:K{r})`.

## Total row

Row 5, under the header: `=SUM(E6:E{last})` in each of E–L (`-` text and phase rows are ignored by `SUM`; group rows add 0). Bold.

## Formulas and locale

- H, I, J, L and the total row are formulas, never fixed numbers.
- Fix bug and Testing use the standard sheet's formulas `=0,2*H{r}` and `=0,3*H{r}`, written for a comma-decimal locale (`vi_VN`). Check the sheet locale first: with a dot-decimal locale write `=0.2*H{r}` and `=0.3*H{r}`. After writing, read back a few I/J cells; if any shows `#ERROR!`, rewrite them as `=H{r}*1/5` and `=H{r}*3/10` and say so.
- Do not use `ROUND` (both `ROUND(x;3)` and `ROUND(x,3)` returned `#ERROR!`); round the input values instead (MD: 3 decimals, trailing zeros dropped).
- Send numbers as numbers, not text, so the sheet locale does not reinterpret the decimal separator.
- Formulas are on unrounded cells, so a sheet total may differ slightly from the chat total; say so in the draft.
