# Edge cases

| Situation | Handling |
|---|---|
| Module unclear | Ask before writing. If the repo has a module table in `docs/brd/README.md`, offer that list as choices |
| Module not in the README table | Never add it to the table yourself. Ask the user for the file name, then remind the owner to update the table |
| `docs/brd/<module>.md` already exists | Update in place, keep old codes, assign next numbers, add a "Lịch sử thay đổi" line. Never rewrite from scratch |
| Dropping a released requirement | Keep the row and code, write "Đã bỏ" + reason in the Ghi chú column; related ACs marked "Đã bỏ" accordingly |
| Feature spans several modules | The module with the main logic writes full BRs; the other writes its part, pointing to the main module's BR codes; record contracts/events in section 9 of both files. If only one module is assigned, write that one and list the part the other owner must write under "Câu hỏi mở" |
| Input too thin (1–2 sentences) | Ask one round of at most 4 questions; if no one answers, keep all 13 sections, fill `[cần xác nhận]`, write "Độ đầy đủ: thấp" in the Nguồn line |
| Two requirements conflict | Do not choose. Record both in "Câu hỏi mở" with sources and who decides; tag related BRs `[cần xác nhận]` |
| Requirement is a technical solution ("dùng Redis") | The BR states the underlying business need; the solution goes in Ghi chú with `[cần xác nhận: lý do nghiệp vụ]` |
| Unmeasurable requirement ("nhanh", "dễ dùng") | Keep it out of ACs. Write `[cần xác nhận: ngưỡng đo được]` and add to "Câu hỏi mở" |
| Numbers exist only in the legacy system, not agreed | Record in section 10 with the source; never copy to section 6 or 11 as a new rule without independent grounds |
| Project has no legacy system | Section 10 keeps its heading, write "Không áp dụng" + reason |
| Repo template differs from the bundled one | Follow the repo template; never "fix" it to look like the bundled one |
| User wants a PRD | Write the BRD first (or use the existing one), then the PRD per `prd-template.md`, FRs pointing to BRs |
| Asks for an estimate | Not in this skill; suggest `nqdev-requirement-estimator` |
| Gives source code | State that the skill does not build requirements from code; ask for legacy docs or a description of behavior to keep. Use code only when the user says it is secondary context: behavior read from code goes only in section 10 with its source (file) and `[cần xác nhận]`, and does not count as grounds for "Giữ". If the user wants a business flow document built from code, suggest `nqdev-business-flow-extractor` (do not switch yourself) |
