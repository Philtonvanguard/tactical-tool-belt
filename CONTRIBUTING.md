# Contributing

Thank you for helping. Small fixes are as useful as new chapters.

## Report a mistake

Open an issue with three things: the chapter number, what it says now, and what it should say. Add a link to a source if you have one.

## Fix something

1. Fork the repository.
2. Edit the file in `book`, `data`, or `templates`.
3. Run `python build.py --check`. It finds missing files, chapter gaps, and leaked secrets in a second.
4. Open a pull request that says what changed and why.

## Add a tool or project

Add it to `data/tools.json` or `data/repos.json` in the category that fits. Appendices A and B are built from those files, so do not edit an appendix by hand.

- The link goes to the official site or repository.
- The note is one plain sentence: what it does and who it is for.
- You have used it, or you ran the check in chapter 82.
- If you work for the company, say so in the pull request.

## Add a chapter

- Name the file `book/089-short-title.md`, using the next free number. The first line is `# Chapter 89: Your Title`.
- Write for someone doing this for the first time. Short paragraphs, direct sentences, no hype.
- Put sources at the bottom under `## Sources`. Open every link before you add it.
- If AI helped you write it, say so in the pull request. Check every fact, title, and link yourself. Chapter 88 explains why.

## What we will not accept

- Anything private: passwords, keys, client names, real email addresses, phone numbers
- Paid placements or affiliate links
- Text copied from a book, course, or website that does not allow it
- Promises of income, medical cures, or legal results
- Explicit content

## License of your work

By opening a pull request you agree to share text and data under CC BY-SA 4.0, and templates and scripts under MIT. You keep your copyright.
