# Chapter 80: Set Up an AI Workspace

A chat window forgets you. A workspace does not. The difference between the two is mostly a few text files.

This is how I set mine up at Vipelex, with the private parts taken out. I use Claude Code for most of it. The same ideas carry over to other agents.

## One folder for the work

Make a single folder for everything an AI may touch. Give each project its own folder inside it.

```
Work/
  CLAUDE.md          rules for everything here
  website/           one folder per project
  newsletter/
  reports/           where finished reports are saved
```

Keep tax records, passwords, and family photos somewhere else. The easiest way to stop an assistant from changing a file is to never open it in that folder.

## The instruction file

Claude Code reads a file called `CLAUDE.md` at the start of every session [1]. Other agents use `AGENTS.md` for the same purpose [2]. Write down what you are tired of repeating.

Good things to put in it:

- Who you are and what the business does, in two lines.
- Writing rules. Mine say no hype, short paragraphs, direct sentences.
- Where things live.
- What needs your approval every time, such as publishing, paying, deleting, or sending.

Be specific. "Run the tests before you say it is done" works. "Be careful" does not.

Keep it short. Anthropic's own guidance is to stay under 200 lines per file, since longer files use more room and get followed less closely [1].

I learned that one in practice. My file grew past 100 lines of rules, targets, and tool lists. I archived it and started over with about 20 lines. I have added things back only when something went wrong without them.

## Memory

Instructions are what you tell the assistant. Memory is what it learns along the way.

Claude Code can keep notes between sessions. A short index loads each time, and the details sit in separate files it opens when needed [1]. You can do the same by hand with any tool that can read a folder.

The habits that make memory useful:

- **One fact per file.** It is easier to fix or delete.
- **Say why.** "We stopped using this vendor" is half a note. "We stopped because bookings were lost during an outage" is a whole one.
- **Use real dates.** "Last week" means nothing in March.
- **Delete what turned out to be wrong.** A wrong note is worse than none.
- **Never store passwords or keys in it.**

A starter set is in `templates/memory/`.

## Skills

A skill is a written procedure the assistant loads when the job comes up [3]. If you have explained the same task three times, write it as a skill.

Good first skills for a small business:

- How you answer email.
- How you prepare for a sales call.
- How you turn one idea into a week of posts.
- How you check a page before it goes live.

More is not better. I once had 81 skills installed, most of them downloaded in bulk. I deleted 74 and kept the seven I had written for my own work. Nothing got worse. Add one back when you can name the failure it would fix.

## Permissions

Decide what the assistant may do alone and what it must ask about. Claude Code lets you set this by tool and by folder [4].

| Action | My default |
|---|---|
| Read files in the work folder | Allowed |
| Edit files in the project folder | Allowed, with version control on |
| Run tests and builds | Allowed |
| Install software | Ask |
| Publish, send, or post | Ask every time |
| Pay, move money, or change passwords | Never. I do it myself |

## How to ask

A good request has four parts:

1. **The outcome.** "A one-page price sheet I can print."
2. **The material.** "Use the prices in this file."
3. **The limits.** "Do not change the wording of the refund policy."
4. **The check.** "Open the PDF and confirm it fits on one page."

The fourth is the one people skip. An assistant that has to prove the work finds its own mistakes before you do.

Chapter 17 has more on prompts. If a task is large, ask for a plan first, fix the plan, then let it work.

## Start this way

1. Make the folder.
2. Copy `templates/CLAUDE-template.md`, fill in the brackets, and save it as `CLAUDE.md`.
3. Put one real project in it.
4. Work for a week. Each time you repeat yourself, add a line to the file.
5. At the end of the week, delete any line that did nothing.

## Sources

1. Anthropic, How Claude remembers your project. <https://code.claude.com/docs/en/memory>
2. AGENTS.md, an open format for guiding coding agents. <https://agents.md/>
3. Anthropic, Extend Claude with skills. <https://code.claude.com/docs/en/skills>
4. Anthropic, Configure permissions. <https://code.claude.com/docs/en/permissions>
5. Anthropic, Building effective agents. <https://www.anthropic.com/research/building-effective-agents>
