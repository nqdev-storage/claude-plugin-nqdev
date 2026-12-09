# Visual Output (optional)

Use only when the environment has `show_widget` (claude.ai) and the user wants a visual presentation. Otherwise present in Markdown per "Required output" in SKILL.md. If the tool requires loading a design guidance module before rendering, do so.

## Layout (top to bottom)

1. 4 metrics: Total hours (range) | DEV review hours (range) | Number of modules | MVP scope (hours)
2. One card per module: name, work-type badge, task list, priority, estimate (range) with 3 values AI | DEV review | Tổng
3. Assumptions and Exclusions (short lists)
4. Risks (icon per severity) and clarifying questions
5. Phase breakdown
6. Totals bar: Tổng DEV, Fix bug, Testing, Total (hours; no PM, no weeks)

If the source is a BRD/PRD: each module card shows the covered BR/FR codes; phases follow the source, different proposals labeled "đề xuất đổi".

## Minimal CSS

Use the environment's color variables (with fallbacks) to support dark mode; never hard-code a light background.

```css
.est-root{font-family:var(--font-sans,system-ui);padding:1rem 0}
.sec{font-size:13px;font-weight:500;color:var(--color-text-secondary,#666);text-transform:uppercase;letter-spacing:.06em;margin:1.5rem 0 .75rem}
.card{background:var(--color-background-primary,transparent);border:.5px solid var(--color-border-tertiary,#8884);border-radius:12px;padding:1rem 1.25rem;margin-bottom:10px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px}
.metric{background:var(--color-background-secondary,#8881);border-radius:8px;padding:1rem;text-align:center}
.metric b{display:block;font-size:24px;font-weight:500}
.badge{font-size:11px;font-weight:500;padding:3px 10px;border-radius:20px;background:#8882}
.row{display:flex;justify-content:space-between;align-items:center;gap:12px}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
```

## Label conventions (displayed in Vietnamese)

- Work type: Frontend, Backend / API, Full-stack, DevOps / Setup, QA.
- Priority: Bắt buộc (MVP), Quan trọng (post-MVP), Nice-to-have (Phase 2).
- Risk: `!` Cao, `~` Trung bình, `?` Cần clarify.
- Every estimate number is shown as a range (low–high), in hours, 0.5 steps.
