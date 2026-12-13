# Chapter 82: Find and Vet Open Source Repos

A repo, short for repository, is a project folder that keeps its full history. Most open source ones live on GitHub. Somebody has probably already built, tested, and given away the thing you are about to pay for.

The hard part is telling the good ones from the abandoned ones. At Vipelex I keep a public library of more than 900 at [blog.vipelex.com/repos](https://blog.vipelex.com/repos/), sorted by the job they do. The full list is in Appendix B. This is how I built it and how I check it.

## How I find them

- **Start from the job.** "Transcribe a meeting on my own computer" finds better projects than "best AI tools".
- **Search GitHub by topic and sort by recent activity.** A busy project with a thousand stars often beats a silent one with twenty thousand.
- **Read the lists other people keep.** Repos with "awesome" in the name are hand-picked directories on one subject.
- **Check what the good ones use.** A solid project names the tools it is built on. Follow those.
- **Ask an assistant, then verify every name.** Models remember projects that have been renamed, archived, or never existed.

That last point deserves a number. I checked a draft list of 642 repos against GitHub. It had 43 that had been renamed and 16 that were archived. That was one list, on one day. Any list starts going stale the moment it is made, including the one in this book.

## The ten-minute check

Open the repo page and answer these before you install anything.

1. **When was the last commit?** Within the past few months is healthy. Finished small tools can be older.
2. **Is it archived?** GitHub shows a banner. Archived means nobody will fix it.
3. **What is the license?** No license means no permission. By default the author keeps all rights, and nobody else may copy, share, or build on it [1].
4. **Who is behind it?** A company, a foundation, or a person with a track record.
5. **What do the open issues say?** Look at the recent ones and whether anyone answers.
6. **Does the README say how to install, run, and remove it?**
7. **Does it run an install script you cannot read?** Read it, or have an assistant explain each line.
8. **What does it ask for?** A notes app has no need for your browser passwords.
9. **Does it phone home?** Search the README for "telemetry" and find the off switch.
10. **Is it the real one?** Copy the link from the project's own website. Fakes with nearly the same name exist.

OpenSSF Scorecard can run an automated set of security checks on a public project [2].

The checklist is in `templates/checklists/repo-vetting.md`, and `templates/skills/repo-check/` turns it into a skill your assistant can run.

## Read the license in one minute

| License | In plain words |
|---|---|
| MIT, BSD, Apache 2.0 | Use it, change it, sell it. Keep the notice. Apache adds a patent grant |
| GPL | If you give out a changed version, share its source under the same license |
| AGPL | Like GPL, and it also covers people using your changed version over a network |
| CC BY, CC BY-SA | For writing and art. Give credit. SA means share your version the same way |
| "Source available" or custom | Not open source. Read it. Many forbid competing with the author |
| None | You may look. You may not use it |

Choosealicense.com explains the common ones [3]. The Open Source Initiative keeps the definition [4]. Ask an attorney before you build a product on anything with a license you do not understand.

## Get a copy

You need Git, which is free. The command for copying a repo is `clone` [5]:

```
git clone --depth 1 https://github.com/OWNER/REPO.git
```

`--depth 1` skips the history and saves space. If you would rather not use commands, press the green Code button on the page and choose Download ZIP.

Put clones in one folder of their own. Having a copy is safe. Running it is the step that needs care.

## Let an assistant walk you through it

This is the prompt I give readers:

> Read this repo's README. Tell me in plain English what it does. Then walk me through setting it up on my machine, one step at a time.

Add a second one:

> Before we install it, list everything this will change on my computer, every outside service it contacts, and how to remove it completely.

## Try it somewhere safe

For anything you do not fully trust, use a container or a virtual machine. Docker is the common choice [6]. If it misbehaves, you delete the container.

For Python projects, use a virtual environment so one tool cannot break another. For Node projects, keep the install inside the project folder.

## Keep the list honest

A saved link is not a working link. I run a script that opens every repo page on my list, follows renames, and flags anything archived, missing, or listed twice. Once a month is enough for most people.

For tools you depend on, write down the version you use and why you chose it. When you update, read the release notes first.

## Give something back

Open source runs on people who fix small things. You can report a clear bug, correct a typo, or answer a question you just figured out. None of that needs code. It also teaches you how projects work, which makes you better at judging the next one.

I put AutoSorter, a small Windows file organizer, on GitHub under the MIT license [7]. It sorts a messy folder and nothing leaves your computer. If you want to see a tiny project with a plain README, start there.

## Sources

1. GitHub Docs, Licensing a repository. <https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository>
2. OpenSSF Scorecard. <https://scorecard.dev/>
3. Choose a License. <https://choosealicense.com/>
4. Open Source Initiative, The Open Source Definition. <https://opensource.org/osd>
5. GitHub Docs, Cloning a repository. <https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository>
6. Docker, Get started. <https://docs.docker.com/get-started/>
7. AutoSorter. <https://github.com/Philtonvanguard/vipelex-autosorter>
8. Scott Chacon and Ben Straub, *Pro Git*, free online. <https://git-scm.com/book/en/v2>
