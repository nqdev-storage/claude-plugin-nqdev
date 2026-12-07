# Baselines & Adjustment factors

The only source of numbers for estimates. Unit: **hours, rounded to 0.5 (30 minutes)**. Numbers are experience-based starting points, not measurements; calibrate with the team's real data (see "Calibration").

## Estimate model

**AI does the work, DEV reviews and gives feedback.** Each row has 3 columns, all end-to-end time until an item is ready to merge:

| Column | Includes |
|---|---|
| **AI** | AI reads context, writes code, tests, docs, runs build/tests, fixes its own errors, and reworks per each feedback round |
| **DEV review** | DEV reads the diff, tries it, comments, re-approves after each fix round |
| **Tổng** | AI + DEV review |

Standard assumptions (restate in each estimate's Assumptions; change when different):
- The AI is a coding agent running in a repo with working build and tests; AI hours are real wall-clock waiting time, not compute time.
- DEV is senior, knows the codebase, reviews each small change; DEV time spent waiting for the AI is not counted in the DEV column.
- BRD/PRD and acceptance criteria are approved.
- On average 1 feedback round for regular items, 2 rounds for business logic or integrations; each round is already in the numbers.
- The AI runs sequentially; independent modules can run in parallel with several agents, but DEV still reviews each part.

The tables below are baselines before context factors.

## Setup & Auth

| Task | AI | DEV review | Tổng |
|---|---|---|---|
| Greenfield setup: repo, basic CI/CD, DB schema + migrations, Docker + deploy script, simple JWT login | 3–6 | 3–5 | 6–11 |
| Simple JWT login (standalone, not part of setup) | 1.5–3 | 2–3 | 3.5–6 |
| SSO + role-based permissions | 4–8 | 5–8 | 9–16 |

Avoid double counting: if the "Greenfield setup" row is used, do not add JWT login.

## Data features (CRUD and add-ons)

| Task | AI | DEV review | Tổng |
|---|---|---|---|
| Simple CRUD (1 entity, list/detail/form) | 1.5–2.5 | 1.5–2.5 | 3–5 |
| CRUD + validation + business logic | 3–5 | 3–4 | 6–9 |
| CRUD + search/filter/sort + pagination | 3–5 | 2.5–4 | 5.5–9 |
| Add-on: DB-level search/filter/sort (on existing CRUD) | 1.5–3 | 1.5–2.5 | 3–5.5 |
| Add-on: dedicated search engine (Elasticsearch...) | 4–7 | 3–5 | 7–12 |
| Add-on: file upload (images, PDF) | 2–3.5 | 2–3 | 4–6.5 |
| Add-on: CSV or Excel import/export | 2–4 | 2–3.5 | 4–7.5 |
| Add-on: XML import/export | 2.5–4.5 | 2.5–4 | 5–8.5 |
| Add-on: audit log + history | 2.5–4 | 2.5–4 | 5–8 |
| Add-on: rollback/restore (on audit log) | 1.5–2.5 | 1.5–2.5 | 3–5 |

## UI

| Task | AI | DEV review | Tổng |
|---|---|---|---|
| Dashboard + stats cards | 1.5–3 | 1.5–2.5 | 3–5.5 |
| Dashboard + charts | 3–5 | 2.5–4 | 5.5–9 |
| Tree view / hierarchy navigation | 2–3.5 | 2–3 | 4–6.5 |
| Diff viewer (side-by-side) | 3–5 | 3–4.5 | 6–9.5 |
| Rich text editor | 2–3.5 | 2–3.5 | 4–7 |
| Drag-and-drop | 2.5–4 | 2.5–4 | 5–8 |
| Responsive mobile (not planned from the start) | +20% of FE | +20% of FE | |
| Multi-language (i18n) | +10–15% of FE | +10–15% of FE | |

## Integrations & advanced

| Task | AI | DEV review | Tổng |
|---|---|---|---|
| REST integration with an external service | 3–6 | 3–5 | 6–11 |
| WebSocket / real-time (with reconnect, conflict, fallback polling) | 6–10 | 5–8 | 11–18 |
| Email notification | 2–3.5 | 2–3 | 4–6.5 |
| Push notification | 2.5–4.5 | 2.5–4 | 5–8.5 |
| Slack / Teams webhook | 1.5–2.5 | 1.5–2 | 3–4.5 |
| Multi-channel notification (email + push + chat) | 3–5 | 3–4.5 | 6–9.5 |
| PDF report | 3–5 | 3–4 | 6–9 |
| Background jobs / queue | 3–5.5 | 3–5 | 6–10.5 |
| Git integration | 4–7 | 4–6 | 8–13 |
| Payment gateway (indicative, confirm per provider; DEV reviews closely, use sandbox) | 6–10 | 6–10 | 12–20 |

AI/ML: no baseline. Treat as R&D, estimate separately with a wide range and say so.

## QA

| Item | How to compute |
|---|---|
| Default QA + UAT (acceptance testers; automated tests written by AI are already in the AI column) | 15–20% of Dev, **one row** |
| Coverage requirement > 80% | +15% of Dev |
| E2E tests (Cypress/Playwright) | +10–15% of Dev |
| Performance testing | AI 2–4, DEV review 3–5, Total 5–9 hours |

## Context factors (apply to the stated column)

| Situation | Adjustment |
|---|---|
| Reviewing DEV is junior or new to the codebase | × 1.3–1.5 DEV column |
| BRD/AC vague or changing often (extra fix rounds) | + 30% both columns |
| Undocumented legacy integration | + 40–60% AI column, + 30% DEV column |
| High security | + 30–50% DEV column |
| Backward compatibility | + 10–15% both columns |
| No environment where the AI can self-test | + 50% DEV column |
| Multiple environments (Dev/Test/Staging/Prod) | + 1–3 hours DEV column |

## Formula

- Dev = Σ modules (factors applied). Sum the AI and DEV review columns separately, Tổng = AI + DEV review.
- QA/UAT = 15–20% × Dev (one row).
- Total = Dev + QA/UAT. Round every number to the nearest 0.5.
- No PM row, no conversion to weeks.
- Feasibility check (with a deadline or fixed team): DEV hours needed = Σ DEV review column + QA/UAT; DEV hour budget = number of DEVs × 24 hours/week × weeks until the deadline (24 is the default review time, the rest is meetings and other work; adjust per team and state it in Assumptions). If DEV hours needed exceed the budget, it is not feasible. The AI column is not part of this comparison, since AI can run in parallel; only warn when AI hours far exceed the available calendar time.

## Worked example

Internal warehouse web app, 2 senior reviewing DEVs, greenfield:

| Module | AI | DEV review | Tổng |
|---|---|---|---|
| Setup (includes JWT) | 3–6 | 3–5 | 6–11 |
| Product CRUD with validation | 3–5 | 3–4 | 6–9 |
| CSV import | 2–4 | 2–3.5 | 4–7.5 |
| Dashboard stats cards | 1.5–3 | 1.5–2.5 | 3–5.5 |
| **Dev** | **9.5–18** | **9.5–15** | **19–33** |

QA/UAT 15–20%: low = 19 × 0.15 ≈ 3; high = 33 × 0.20 ≈ 6.5. **Total 22–39.5 hours.**

Feasibility (if deadline is 1 week): DEV hours needed = 9.5–15 + 3–6.5 = 12.5–21.5; DEV budget = 2 × 24 × 1 = 48. Feasible.

## Calibration

These numbers are starting points. After each finished plan, compare `estimated_hours` with `time_spent_hours` (skill `nqdev-write-plan`) and adjust baselines to match the real speed of the team and the AI tools in use.

## Commonly underestimated traps

- "Simple login": add forgot password, session, remember me, security headers; DEV must scrutinize the security part.
- "Show data from an API": add error/loading/empty states, pagination, caching.
- "Real-time": add reconnect, conflict resolution, fallback.
- "Permissions": each new role brings more tests, edge cases and DEV review time.
- "Export Excel/PDF": add formatting, pagination, performance on large datasets.
- AI writes fast but DEV review does not speed up as much: business logic, data migration, third-party integrations and security need close review, so the DEV column hardly shrinks.
- The AI cannot self-verify without a test environment or API docs: DEV must test by hand, so add the matching factor.
