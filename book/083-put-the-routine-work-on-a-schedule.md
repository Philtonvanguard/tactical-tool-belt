# Chapter 83: Put the Routine Work on a Schedule

Some work has to happen every day and never feels urgent. Checking that the website is up. Reading the overnight mail. Confirming the backup ran. Those jobs are the first ones to hand to an assistant, and the easiest to get wrong.

## What to schedule first

Pick jobs that meet all four:

1. You do them at least weekly.
2. You can describe a good result in two sentences.
3. A bad run does no harm. Reading and reporting is safe. Sending is not.
4. Somebody will look at the output.

Good first picks for a small business:

| Routine | When | What it leaves you |
|---|---|---|
| Morning brief | Weekdays, 7 AM | One page: today's meetings, mail that needs a reply, the one number |
| Site check | Daily | Is each page up, does the contact form still work |
| Weekly review | Friday, 4 PM | What moved, what did not, what is next (chapter 77) |
| Backup check | Weekly | Did the file get made, how big, how many items inside |
| Subscription audit | Monthly | What you pay for and have not opened |
| Link check | Monthly | Broken links on your own site |

Starter files for several of these are in `templates/routines/`.

## Where they run

Claude Code's desktop app can run scheduled tasks in two places [1]. A local task runs on your computer, with your files, and only fires while the app is open and the computer is awake. A cloud task runs even when your computer is off, and works on an online copy of the project.

If the computer was asleep, the app makes up for it with one catch-up run when it wakes. A task set for 7 AM may run at noon. Write the instructions so that still works.

You do not need an AI for every schedule. Windows Task Scheduler, cron on Mac and Linux, and n8n all run things on time. Use a plain script when the steps never change. Use an assistant when the job needs reading and judgment.

## How to write one

A scheduled run has nobody to ask. Everything it needs must be in the instructions.

```
Goal: one sentence.
Read: the exact folders, pages, or tools.
Do: numbered steps.
Never: send, publish, delete, or pay.
Output: the file name, where it goes, and how long it may be.
If something fails: write what failed at the top of the report. Do not guess.
Check: open the report file and confirm it is not empty before finishing.
```

Keep the output short. A two-page report every morning stops being read by the second week.

## What went wrong for me

I have run routines like these daily at Vipelex. Each of these cost me time, and each has a cheap fix.

**A success that did nothing.** One routine ran nine times and never finished its work. The scheduler still marked several of those runs as successful. The scheduler only knew that the program had started and stopped. Now each routine proves the result: the file exists, the date is today, the count is above zero.

**A question nobody answered.** An unattended run stopped to ask for permission and waited all day. Every later run queued behind it. Run a new routine once by hand while you are sitting there, approve what it needs, and only then schedule it.

**The wrong day.** A script that names files by date used a function that returns the date in UTC [2]. On the US East Coast, anything after 7 or 8 PM got tomorrow's date. The next morning the script found "today's" file already there and did nothing. Use local dates for anything a person reads.

**The same finding every day.** A daily check kept reporting the same ten items as if they were new. Now it reads its last report first and only tells me what changed.

**The alarm that cried wolf.** A health check sent about a hundred copies of the same alert while one service was down. Alerts like that get switched off, and then the next real problem has no alarm at all. Send one message when something breaks and one when it recovers.

## The weekly ten minutes

Once a week, open the list of routines and ask of each one:

- Did it run? Look at the output file, not the status light.
- Did I read what it wrote?
- Did I do anything because of it?

Two weeks of "no" to the last question means turn it off. A routine nobody reads is only a cost.

## Sources

1. Anthropic, Schedule recurring tasks in Claude Code Desktop. <https://code.claude.com/docs/en/desktop-scheduled-tasks>
2. MDN Web Docs, Date.prototype.toISOString(). <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toISOString>
3. n8n, workflow automation. <https://n8n.io/>
