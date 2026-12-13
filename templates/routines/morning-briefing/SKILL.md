---
name: morning-briefing
description: Weekday morning briefing. Checks email and calendar, flags urgent items, lists today's meetings and the top three priorities.
---

# Morning Briefing

Read the "Routine settings" section of `~/.claude/CLAUDE.md` first. This routine uses: Urgent email keywords, Meeting types that need prep, Reports folder. If any of those is missing or still in [brackets], say which one at the top of the briefing and continue with sensible defaults.

Needs: an email connector (Gmail or Outlook) and a calendar connector. If either is not connected, say so in one line and brief from what is available.

## Email
1. Pull unread messages from the last 12 hours.
2. Flag any message containing an urgent keyword from settings.
3. Sort flagged items into: reply today, reply this week, can wait.
4. Group automated reports and notifications into one line. Do not summarize each.

## Calendar
1. Pull today's events.
2. Flag meetings that match a "needs prep" meeting type.
3. Note any deadline due today.
4. Classify the day: Heavy (3 or more meetings), Moderate (1 to 2), Light (none).

## Output

```
## MORNING BRIEFING: [Day, Date]

### TODAY AT A GLANCE
- Meetings: [count] | [times and titles]
- Emails needing action: [count]
- Urgent flags: [list or "none"]
- Day type: [Heavy / Moderate / Light]

### EMAIL
FROM | SUBJECT | ACTION NEEDED (by when) | 1 to 2 sentence summary
[If none: "Nothing urgent overnight."]

### MEETINGS
TIME | WITH | PREP NEEDED (yes/no, and what)

### YESTERDAY'S NUMBERS
[If the reports folder has a report from yesterday, give its headline line. Otherwise skip this section.]

### TODAY'S FOCUS
1. [Most time-sensitive action]
2. [Second priority]
3. [Third, only if it is genuinely important]
```

Rules: read only. Do not send, archive, delete, or mark anything read. Keep it readable in under three minutes.
