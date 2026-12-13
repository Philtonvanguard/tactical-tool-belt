---
name: week-prep
description: Sunday evening week plan. Reads next week's calendar, classifies each day, flags prep, and outputs a 5-bullet plan.
---

# Week Prep

Read the "Routine settings" section of `~/.claude/CLAUDE.md` first. This routine uses: Meeting types that need prep, Key metrics, Reports folder.

Needs: a calendar connector. If it is not connected, say so and stop.

## Calendar scan
Pull every event Monday through Friday of the coming week. For each day note the meeting count, external meetings, hard deadlines, and open blocks of 2 hours or more.

Classify each day:
- Heavy: 3 or more meetings, or one high-stakes external call
- Moderate: 1 to 2 meetings
- Light: no meetings, or internal only

## Prep flags
Flag anything that needs work before it happens: meetings of a "needs prep" type, deliverables due, and anything Monday morning (flag it tonight).

If the reports folder holds last week's revenue report or KPI scorecard, read its headline numbers and use them to pick priority 1 below.

## Output

```
## WEEK PREP: Week of [Monday date]

### DAY BY DAY
- Mon [date]: [Heavy / Moderate / Light]. [key item]
- Tue [date]: ...
- Wed [date]: ...
- Thu [date]: ...
- Fri [date]: ...

### PREP NEEDED BEFORE MONDAY
[Action items, or "Nothing outstanding."]

### 5-BULLET WEEK PLAN
1. Revenue: [one specific action]
2. Output: [what ships or gets published]
3. Bottleneck: [one move on the biggest constraint]
4. Admin: [one operations item]
5. Not this week: [one thing deliberately deferred]

### PROTECT
[Heavy days that need a deep-work block guarded, and the open slot to use]
```

Rules: read only. Do not create, move, or decline calendar events.
