---
name: monthly-finance-snapshot
description: First of the month. Closes out last month with a simple P&L, cash position, tax reserve check, and debt progress. Saves a dated report.
---

# Monthly Finance Snapshot

Read the "Routine settings" section of `~/.claude/CLAUDE.md` first. This routine uses: Revenue source, Expense source, Revenue streams, Monthly revenue target, Tax reserve percent, Debts to track, Reports folder.

This is a bookkeeping summary, not tax or investment advice. Say so in the report footer.

## Gather (for last calendar month)
1. Revenue by stream, from the revenue source. Also read last month's weekly reports in the reports folder and use them to cross-check.
2. Expenses by category, from the expense source. Use these categories unless the files already have their own: Software and subscriptions, Infrastructure and hosting, AI and API costs, Contractors, Marketing, Debt payments, Other.
3. Cash balances, if a connected tool provides them. Otherwise list them under "NUMBERS NEEDED".

Never invent a figure. Anything you cannot get goes under "NUMBERS NEEDED" with where to find it.

## Calculate
- Net profit = revenue minus operating expenses (exclude debt principal and transfers to the tax reserve).
- Tax reserve owed = revenue times the tax reserve percent. Compare to what was actually set aside, if known.
- Debt progress: for each debt in settings, balance, payments last month, and months to payoff at that rate.
- Target: last month's revenue versus the monthly target.

## Output
Save to `[Reports folder]/finance-[YYYY-MM].md`:

```
# Finance Snapshot: [Month Year]

## NUMBERS NEEDED
[Only if anything is missing]

## P&L
| Line | Amount |
|---|---|
| Revenue: [stream] | |
| Total revenue | |
| Expenses: [category] | |
| Total expenses | |
| Net profit | |

## Target
Target: [X] | Actual: [X] | Gap: [X]

## Tax Reserve
Should hold: [X] | Holds: [X or unknown] | Status: FUNDED / SHORT by [X]

## Debt
[Each debt: balance, paid last month, months to payoff]

## Flags
[Anything off: a category up more than 25% month over month, reserve short, revenue below target]

## One constraint
[One sentence: the single money issue that most limits next month]

Summary only. Not tax, legal, or investment advice.
```
