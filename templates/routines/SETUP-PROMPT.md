# Setup prompt

Open the Claude desktop app, go to the Code tab, and start a session in your home folder. Paste everything below the line, with the kit path filled in.

---

I downloaded a set of Claude routines to [PATH TO THIS FOLDER]. Set it up for me:

1. Read README.md, ../CLAUDE-template.md, and the SKILL.md in each folder here.
2. Interview me to fill in CLAUDE-template.md. Ask a few questions at a time, not all at once. Suggest sensible defaults from what you can see on this computer (folder paths, connected tools).
3. Add the filled-in sections to ~/.claude/CLAUDE.md. If that file already exists, append; do not overwrite anything in it. Show me the result.
4. Ask which routines I want, using the schedule table in README.md. Recommend starting with morning-briefing, week-prep, and memory-consolidation.
5. For each routine I pick, create a scheduled task: the folder name as the task ID, the SKILL.md description as the description, the SKILL.md body (everything below the front matter) as the prompt, and the cron schedule from README.md. Adjust times if I ask.
6. Run each new task once now so I can approve any permission prompts while I am here.
7. List the connectors each chosen routine needs that I have not connected yet, and tell me where to connect them.
