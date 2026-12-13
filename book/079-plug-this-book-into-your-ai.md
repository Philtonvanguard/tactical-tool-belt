# Chapter 79: Plug This Book Into Your AI

The first pages of this book say that AI assistants are great, yet without a place to reference, good luck. This chapter closes that loop. The book is now a reference your assistant can read.

Every chapter is a plain text file. Any assistant that can open a file can use it, and so can you.

## Three ways to use it

**The quick way.** Open the chapter you need, copy it, and paste it into any chat with your question under it. This works everywhere and costs nothing to set up.

**The project way.** Claude, ChatGPT, and Gemini all let you keep files in a project or workspace. Upload the five or six chapters that match your work. Leave the rest out. A tight set gives better answers than the whole shelf.

**The agent way.** Download the repository and open it with a coding agent such as Claude Code. The agent reads the index, finds the right chapter, and answers from it. This is the best option, and the rest of the chapter covers it.

## Why not paste the whole book?

It is close to 200,000 words, plus the tool and repo lists. Some models can accept that much. Most answers need one chapter. Extra text costs money, slows the reply, and gives the model more ways to wander.

Better to hand it a map and let it fetch. The `llms.txt` file in the repository is that map: one line per chapter with a link. The format is a public proposal for giving language models a short guide to a larger body of text [1].

## Install the skill

A skill is a folder with a `SKILL.md` file that tells an agent how to do one job. The agent reads only the name and description until the job comes up, then loads the rest [2]. The format started at Anthropic and is now an open one used by many tools [3].

This book ships with one, in `templates/skills/tactical-tool-belt/`. To install it for Claude Code:

1. Download or clone the repository to a folder you will keep.
2. Copy `templates/skills/tactical-tool-belt` into the `.claude/skills` folder in your home directory.
3. Open the copied `SKILL.md` and set the path to where you put the repository.
4. Start a new session and ask a question the book covers.

## Prompts that work

Ask for the source. It keeps the answer tied to the page.

> Using the Tactical Tool Belt, give me the steps to register an LLC. Name the chapter you used. Then list which parts depend on my state and where I should confirm them.

> Read chapters 8, 9, and 53. I run a two-person cleaning company. Make me a checklist for my first 60 days, in order, with one line on why each step matters.

> Read chapter 12. Draft a one-page service agreement outline from it. Mark every clause an attorney should look at.

> Compare what chapter 49 says about domains with the current documentation from my registrar. Tell me where the book is out of date.

That last one is the most useful habit in this book. Prices, laws, and screens change. Make the assistant check.

## Make it yours

You have permission to change this book. The license asks for two things: credit the original, and share your changed version under the same terms.

Some ideas:

- Cut it down to the ten chapters your trade needs and hand it to new hires.
- Swap the examples for your own.
- Translate a chapter.
- Replace the tool list with the tools your company pays for.
- Add the chapter you wish had been here.

If your change would help everyone, send it back. `CONTRIBUTING.md` explains how. You do not need to know how to code.

## What to check before you trust an answer

1. Did it name the chapter? If not, ask.
2. Is it about law, tax, medicine, or money? Confirm it with a licensed professional.
3. Is there a price, a date, or a form number in it? Look it up at the source.
4. Would being wrong cost you more than an hour? Then spend ten minutes checking.

## Sources

1. The /llms.txt file proposal. <https://llmstxt.org/>
2. Anthropic, Extend Claude with skills. <https://code.claude.com/docs/en/skills>
3. Agent Skills open format. <https://agentskills.io/>
4. AGENTS.md, an open format for guiding coding agents. <https://agents.md/>
