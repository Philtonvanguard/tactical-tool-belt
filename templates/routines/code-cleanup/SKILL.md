---
name: code-cleanup
description: Weekly report of dead code and near-duplicate logic across your code folders. Re-tests last week's findings, then looks at one new angle. Report only.
---

# Code Cleanup Report

Read the "Routine settings" section of `~/.claude/CLAUDE.md` first. This routine uses: Code folders, Reports folder. If Code folders is "none", reply "No code folders configured." and stop.

This routine REPORTS. It does not edit, delete, commit, or open pull requests. The owner picks what to act on.

## Step 1: Carry over
Open the newest `code-cleanup-*.md` in the reports folder. Re-check each finding: still there, fixed, or gone. Do this first so the run is not spent re-finding the same items.

## Step 2: One new angle
Pick one angle not covered in the last two reports and go deep on it:
- Unused files: modules nothing imports, scripts nothing calls
- Unused exports and functions
- Near-duplicate functions or files that could be one
- Dead config: environment variables, flags, or settings nothing reads
- Stale dependencies: packages listed but never imported
- Commented-out code blocks older than the surrounding code

Use the project's own tools when installed (for example `knip` or `ts-prune` for JavaScript and TypeScript, `vulture` for Python). Otherwise trace imports by search. Before calling something dead, search the whole folder for its name, including strings and config, since code can be loaded by name.

## Step 3: Report
Save to `[Reports folder]/code-cleanup-[YYYY-MM-DD].md`:

```
# Code Cleanup: [Date]
Angle this week: [angle]

## Carried over
| Finding | Status |

## New findings
| Confidence | What | Where | Why it looks dead or duplicated | Suggested change |
(Confidence: high = nothing references it; medium = only tests or comments do; low = may be loaded dynamically)

## Easiest win
[One change that removes the most code with the least risk]
```
