---
name: security-audit
description: Weekly read-only security check of this computer and your project folders. Re-tests last week's findings first, then reports new ones with fixes.
---

# Security Audit

Read the "Routine settings" section of `~/.claude/CLAUDE.md` first. This routine uses: Workspace folder, Code folders, Reports folder.

This audit is READ ONLY. Do not change settings, delete files, kill processes, install anything, or edit code. Recommend; the owner decides.

## Step 1: Carry over last week
Open the newest `security-*.md` in the reports folder. Re-test every open finding in it and mark each one FIXED, STILL OPEN, or CAN'T TELL. Do this before looking for anything new; otherwise every week re-discovers the same list.

## Step 2: Check
1. Secrets in files: scan the workspace and code folders for API keys, tokens, private keys, and passwords in plain text (`.env` files included). Report file and line only, never the value.
2. Exposed repos: for each git repo in the code folders, check whether any tracked file contains a secret, and whether `.env` is in `.gitignore`.
3. Dependencies: where a project has a lockfile, run its audit command (`npm audit --omit=dev`, `pip-audit`, or similar) if the tool is installed. Report high and critical only.
4. System basics (Windows: PowerShell; Mac: Terminal): firewall on, built-in antivirus on and up to date, OS updates pending, disk encryption status.
5. Startup items and scheduled tasks: list anything unfamiliar that launches at login or on a schedule. Flag; do not remove.
6. Listening ports: list programs accepting network connections. Flag anything open to the network that the owner would not expect.

## Step 3: Report
Save to `[Reports folder]/security-[YYYY-MM-DD].md`:

```
# Security Audit: [Date]

## Carried over
| Finding | Status | Note |

## New findings
| Severity | Finding | Where | Fix |
(Severity: critical, high, medium, low)

## Recommended this week
[The one or two fixes worth doing first, with exact steps]
```

Reply with the count of open findings by severity and the top recommendation.
