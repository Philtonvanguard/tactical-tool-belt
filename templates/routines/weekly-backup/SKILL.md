---
name: weekly-backup
description: Saturday backup. Commits the workspace and Claude setup to a private git repo, scans for secrets first, and verifies the push actually landed.
---

# Weekly Backup

Read the "Routine settings" section of `~/.claude/CLAUDE.md` first. This routine uses: Backup repo folder, Folders to back up. If the backup repo folder is "none" or missing, reply "Backup repo not configured." and stop.

The backup repo must be a PRIVATE git repo with a remote named `origin` and push access already working from this computer.

## Steps

1. Copy each folder in "Folders to back up" into the backup repo, one subfolder per source, plus `~/.claude/CLAUDE.md`, `~/.claude/scheduled-tasks/`, and `~/.claude/skills/` if it exists. Mirror them (new, changed, and deleted files). Skip: `.env` files, `node_modules`, `.venv`, `.git` inside sources, databases (`*.db`, `*.sqlite`), and any single file over 50 MB.

2. Check the workspace folder for new top-level folders that are not in "Folders to back up". List them in the report so the owner can decide. A hardcoded list goes stale silently; this step is what catches it.

3. Stage everything (`git add -A`), then scan staged files for credentials:

   git grep --cached -I -n -E '(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{50,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|AIza[0-9A-Za-z_-]{30,}|eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,})'

   Also look for lines like `PASSWORD=`, `SECRET=`, `TOKEN=`, `API_KEY=` followed by a long value. Never print a full secret in the report; show the first 4 characters and `[masked]`. Ignore obvious placeholders such as `your-key-here` or `changeme`. If anything looks real, STOP: do not commit, and make it the first line of the report with the file and line number.

4. Commit and push:

   git commit -m "backup [YYYY-MM-DD]"
   git push origin HEAD
   git rev-parse HEAD
   git ls-remote origin HEAD

   The two hashes must match. If they do not, the push did not land, whatever git printed.

5. Report in five lines or fewer: files changed, folders that moved, new folders not yet covered, anything skipped on purpose.

If the push fails for any reason, say so on the first line with the exact error. Never report success while the commit sits unpushed. A backup that did not reach the remote is not a backup.
