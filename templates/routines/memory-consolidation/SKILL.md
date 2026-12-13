---
name: memory-consolidation
description: Nightly memory pass. Reviews today's output, saves what is worth keeping, and flags memory that has gone stale.
---

# Memory Consolidation

Read the "Routine settings" section of `~/.claude/CLAUDE.md` first. This routine uses: Workspace folder, Reports folder.

Claude Code keeps memory under `~/.claude/projects/<project>/memory/`, with a `MEMORY.md` index in each. Review every memory folder that exists there.

## Step 1: Scan today's output
List files created or modified today in the reports folder and the workspace folder. For each one, decide whether it changes a fact worth remembering: a price, a status, a decision, a new tool, a resolved problem.

## Step 2: Check each memory file
Ask of each one: is this still true? Signs it has gone stale:
- A price, date, or number that today's files contradict
- A blocker described as open that has been resolved
- A project described as "not live" that is now live
- A tool or service no longer in use

## Step 3: Act
- Confirmed by today's files: update the line with the current fact and today's date.
- Probably stale but not proven: add `[NEEDS CHECK: reason]` to the line. Do not rewrite on inference alone.
- Clearly stale: move it to an `## Archived` section at the bottom of that file with `[STALE: reason]`. Never delete memory.
- New fact worth keeping: add it to the right memory file, or create a new file if none fits, and add a one-line pointer in that folder's `MEMORY.md`.

## Step 4: Keep the index lean
Each `MEMORY.md` is an index, one line per memory file. No content in the index itself.

## Output

```
## MEMORY PASS: [Date]
Files scanned today: [count]
Memory files reviewed: [count]
Updated: [file: what changed]
Flagged for checking: [file: why]
Archived: [file: why]
Health: [one sentence]
```

Rule: accurate and short beats complete and partly wrong.
