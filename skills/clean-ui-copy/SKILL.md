---
name: clean-ui-copy
description: Keep frontend interfaces free of redundant explanatory text that narrates the page, layout, controls, or displayed data. Use when generating, redesigning, or auditing web pages, dashboards, forms, modals, data tables, charts, or interactive HTML prototypes.
metadata:
  version: 1.0.0
---

# Clean UI Copy

Let layout hierarchy, labels, numbers, units, and standard controls speak for themselves. Do not pad interfaces with prose that explains what the page is, how standard controls work, or what the visible data already shows.

## Default rule

Start every new view or component with **zero** subtitles, helper paragraphs, card captions, chart narrations, or footer notes. Add text only when it satisfies one of the required cases below or comes verbatim from the user's product copy.

## Remove these AI narration patterns

- **Page and section introductions:** Taglines or lead paragraphs under titles that restate the screen name or purpose (e.g., “This dashboard lets you view and manage orders”, “本页面用于展示和管理订单数据”).
- **Data and chart narration:** Sentences summarizing visible counts, sort order, or trends beside KPI cards, tables, or charts (e.g., “Showing 12 records sorted by date”, “该图表直观展示了近期增长趋势”) unless the user explicitly asked for an analytical summary.
- **Layout and control instructions:** Obvious usage hints for standard widgets (e.g., “Click the button below to submit”, “Use the search box above to filter”, “Scroll horizontally to view more columns”, “点击卡片查看详情”).
- **Filler and marketing microcopy:** Empty reassurance badges, decorative descriptions, or whitespace-filling taglines (e.g., “Real-time sync enabled”, “高效安全地管理您的工作流”).
- **Redundant field helpers:** Helper text that repeats the field label or placeholder (e.g., label `Email` with helper `Enter your email address`).
- **Over-explained empty or loading states:** Multi-sentence apologies or feature pitches where a short state label plus one primary action is enough.

## Keep only necessary copy

- **Labels, units, and real constraints:** Field labels, currency/measurement units, required markers, and concrete validation rules that the user cannot guess (e.g., `8–32 chars, letters and numbers`).
- **Consequence warnings:** Clear impact statements before destructive, billing, publishing, or irreversible actions.
- **Actionable state feedback:** Specific error messages with how to fix them, concise empty states paired with a next action, active loading/success/failure status, and terse counts (e.g., `12 items`, not a full sentence).
- **Non-obvious definitions or caveats:** Calculation formulas, timezones, sampling notes, or sync lag that cannot be inferred from the label—prefer compact tooltips, `?` triggers, or short inline tags over body paragraphs.
- **Accessible names:** Non-visual semantics such as `aria-label` on icon-only buttons, visually hidden labels, and `aria-describedby` links for screen readers.

## Copy audit before finishing

Before finishing any UI generation or edit, scan every `<p>`, subtitle, description, caption, helper text, hint, banner, and footnote you wrote or touched:

1. Preserve copy explicitly required by the user, spec, or design source.
2. For every remaining text element, ask: *If I delete this, can a user still understand the data and complete the task accurately?*
3. If yes, delete the text and collapse any leftover spacing or wrapper containers.
