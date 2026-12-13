---
name: weekly-kpi-scorecard
description: Monday morning scorecard. Tracks your 3 to 5 key metrics week over week from saved reports and names the one metric to move this week.
---

# Weekly KPI Scorecard

Read the "Routine settings" section of `~/.claude/CLAUDE.md` first. This routine uses: Key metrics, Reports folder, Workspace folder.

## Gather
For each key metric in settings, find last week's value. Look in this order:
1. The newest `weekly-*.md` and `finance-*.md` in the reports folder.
2. Any tracker file in the workspace folder whose name contains kpi, metrics, okr, or tracker.
3. A connected tool that holds the number (CRM, payment processor, analytics).

If a value cannot be found, write "no data" and name where it should come from. Do not estimate.

## History
Keep a running file at `[Reports folder]/kpi-history.csv` with columns: week_start, metric, value. Append this week's rows. Create the file if it does not exist.

## Output
Reply with:

```
## KPI SCORECARD: Week of [Monday date]

| Metric | Last week | Week before | 4-week trend | Status |
|---|---|---|---|---|
| [metric] | | | up / flat / down | on track / watch / off track |

### Move this week
[One metric, why it matters most right now, and one concrete action to move it]

### Data gaps
[Metrics with no data and where to start tracking them, or "None."]
```
