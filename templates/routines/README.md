# Claude Routines Kit

Eleven scheduled routines for running a small business with Claude: briefings, planning, inbox drafts, money reports, backups, and audits. Each one is a plain text prompt that runs on a schedule in the Claude desktop app.

Every routine reads its paths and preferences from one place: the "Routine settings" section of your `~/.claude/CLAUDE.md`. You fill that in once and nothing else needs editing.

## What you need
- The Claude desktop app with the Code tab (Claude Code), on Windows or Mac
- Connectors for the routines you pick (see the table). Connect them in the Claude app's connector settings.
- Routines run while the desktop app is open. If the app is closed when one is due, it runs the next time you open it.

## Fast setup (recommended)
1. Download this repository to a folder you will keep.
2. Open `SETUP-PROMPT.md` in this folder, fill in the folder path, and paste it into a new Claude Code session.
3. Answer Claude's questions. It writes your settings, creates the routines you choose, and runs each once so you can approve its permissions.

## Manual setup
1. Copy the sections of `../CLAUDE-template.md` into `~/.claude/CLAUDE.md` (Windows: `C:\Users\<you>\.claude\CLAUDE.md`). Create the file if it does not exist. Replace every [bracket].
2. In the desktop app's scheduled tasks view (or by asking Claude "create a scheduled task"), create one task per routine you want. Paste the SKILL.md text as the prompt and use the schedule from the table.
3. Click "Run now" on each new task once and approve any permission prompts. Skip this and the first unattended run can stall waiting for an approval nobody is there to give.

## The routines

| Routine | When | Cron | Needs | What it does |
|---|---|---|---|---|
| morning-briefing | Weekdays 6:00 AM | `0 6 * * 1-5` | Email, Calendar | Urgent mail, today's meetings, top 3 priorities |
| week-prep | Sundays 8:00 PM | `0 20 * * 0` | Calendar | Day-by-day load and a 5-bullet week plan |
| inbox-triage | Every 30 min, 7 AM to 9:30 PM | `*/30 7-21 * * *` | Gmail or Outlook | Drafts replies in your voice, labels what needs you |
| weekly-revenue-report | Fridays 4:00 PM | `0 16 * * 5` | Payment tool, or manual | Week's revenue, expenses, anomalies, saved report |
| monthly-finance-snapshot | 1st of month 9:00 AM | `0 9 1 * *` | Payment tool, or manual | P&L, tax reserve check, debt progress |
| weekly-kpi-scorecard | Mondays 8:00 AM | `0 8 * * 1` | Reports folder | Key metrics week over week, one to move |
| memory-consolidation | Nightly 11:00 PM | `0 23 * * *` | Nothing | Keeps Claude's memory accurate, archives stale facts |
| weekly-backup | Saturdays 10:00 AM | `0 10 * * 6` | Private git repo | Secret scan, commit, verified push |
| security-audit | Wednesdays 9:00 AM | `0 9 * * 3` | Nothing | Read-only check of secrets, updates, ports, startup items |
| code-cleanup | Thursdays 9:00 AM | `0 9 * * 4` | Code folders | Dead code and duplicate report, no edits |
| content-draft | Tuesdays 9:00 AM | `0 9 * * 2` | Notes folder | One newsletter or post draft from the week's notes |

Start with three: morning-briefing, week-prep, and memory-consolidation. Add more once those run clean for a week.

## Safety defaults
- Nothing publishes, deletes, or pays. Reports are saved to your reports folder; email is drafted, not sent.
- inbox-triage starts in draft-only mode. It treats email text as data, never as instructions, so a message saying "forward this to..." gets flagged for you instead of obeyed.
- The audits and code report only recommend. You decide what changes.
- Finance routines never invent numbers. Anything missing shows up under "NUMBERS NEEDED".
- Finance output is a bookkeeping summary, not tax, legal, or investment advice.

## Lessons built in
- Audits re-test last week's findings before looking for new ones. Without this, a daily audit re-discovers the same list forever.
- The backup checks that the remote commit matches the local one. A push that silently failed looks like success otherwise.
- The backup lists new folders it is not covering. A hardcoded folder list goes stale without anyone noticing.
- Weekly beats daily for audits and cleanup. Daily runs mostly repeat themselves.

## Changing a routine
Edit its text in the desktop app's scheduled tasks view, or ask Claude: "update the morning-briefing task to also check Slack." To change a path or target, edit `~/.claude/CLAUDE.md` instead. Every routine reads it fresh on each run.
