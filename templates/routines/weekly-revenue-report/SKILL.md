---
name: weekly-revenue-report
description: Friday afternoon revenue report. Pulls this week's sales and expenses, compares to last week, flags anomalies, saves a dated report.
---

# Weekly Revenue Report

Read the "Routine settings" section of `~/.claude/CLAUDE.md` first. This routine uses: Revenue source, Expense source, Revenue streams, Monthly revenue target, Reports folder.

## Revenue
- If the revenue source is a connected tool (Stripe, Shopify, Square, PayPal), pull Monday through today: gross revenue, transaction count, revenue by stream, refunds, disputes, net.
- If it is "manual" or the connector is not available, write the report with a "NUMBERS NEEDED" section at the top listing exactly which figures to pull and from where. Do not invent numbers.

## Expenses
- If the expense source is a folder, read the newest export in it for this week.
- If it is "manual", list expenses under "NUMBERS NEEDED".

## Comparison
Find last week's `weekly-*.md` in the reports folder and compute week-over-week change. If there is none, say "First report, no comparison."

## Anomaly flags
Flag when:
- Gross revenue is more than 30% below last week
- Refunds exceed 5% of gross
- Any single transaction is unusually large for this business (more than 5 times the average)
- Any weekday had zero sales
- A product or stream appeared that was not there last week

## Output
Save to `[Reports folder]/weekly-[YYYY-MM-DD].md`:

```
# Weekly Revenue Report: Week Ending [Date]

| Metric | This Week | Last Week | Change |
|---|---|---|---|
| Gross Revenue | | | |
| Transactions | | | |
| Refunds | | | |
| Net Revenue | | | |
| Expenses | | | |
| Net Profit | | | |

## Month to Date
Target: [X] | MTD: [X] | Days left: [X] | Daily pace needed: [X] | On pace: YES / NO

## By Stream
- [Stream]: [amount] ([count] transactions)

## Anomalies
[List, or "None detected."]

Generated: [timestamp]
```

Then reply with the headline line: net revenue, change versus last week, and on pace yes or no.
