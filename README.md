# Tactical Tool Belt

A free, open source reference by Phil M Spin. Tools, checklists, and plain facts for starting and running a business, managing money, working with AI, and everyday life.

Read it. Give it to your AI assistant. Change it. Share it.

## Get the book

Download the format you want from the [latest release](https://github.com/Philtonvanguard/tactical-tool-belt/releases/latest).

| File | Best for |
|---|---|
| `tactical-tool-belt.pdf` | Printing, or reading on a computer. Has bookmarks and a linked contents page |
| `tactical-tool-belt.epub` | Phones, tablets, and e-readers. Kindle takes it through Send to Kindle |
| `tactical-tool-belt.html` | One web page. Works offline and searches fast |
| `tactical-tool-belt.md` | The whole book in one Markdown file, for note apps and AI tools |
| `tactical-tool-belt.txt` | Plain text |
| `templates.zip` | Only the templates |

You can also read every chapter here on GitHub, in the [`book`](book) folder.

## What is inside

- **88 chapters.** Chapters 1 to 76 are the original book. Chapters 77 to 88 are new, and ten of them cover working with AI.
- **429 tools** and **934 open source projects**, sorted by job, each with a one-line note. See [`data`](data).
- **Templates you can copy:** checklists, AI instructions, skills, and eleven scheduled routines. See [`templates`](templates).
- **Sources.** New chapters cite their sources at the bottom. Appendix C lists every web source in the book.

| Looking for | Start at |
|---|---|
| Starting a company | Chapters 8, 9, 12, 47, 49 |
| Money and credit | Chapters 20, 21, 24, 29 |
| Sales and marketing | Chapters 1, 2, 61, 66, 71 |
| Running a team | Chapters 14, 18, 31, 46, 75 |
| Setting up AI | Chapters 79 to 88 |
| Finding free software | Chapter 82, then Appendix B |

## Use it with an AI assistant

1. Download this repository (green **Code** button, then **Download ZIP**) and unzip it.
2. Point your assistant at the folder and say: "Read `llms.txt` first. Open only the chapters you need, and tell me which ones you used."
3. For a permanent setup, install the skill in [`templates/skills/tactical-tool-belt`](templates/skills/tactical-tool-belt). Chapter 79 has the steps.

[`llms.txt`](llms.txt) lists every chapter with its topics, so an assistant can find the right page without loading all 200,000 words.

## Make your own version

Edit the files in `book`, then build:

```
pip install -r requirements.txt
python build.py
```

The files appear in `dist`. The PDF needs Chrome, Edge, or Chromium on your computer. Everything else needs only Python 3.9 or newer.

The build stops if it finds anything shaped like a password, a key, a private folder path, or a real email address.

## Help improve it

Corrections, new tools, and whole chapters are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. [CHANGELOG.md](CHANGELOG.md) lists what changed from the first edition.

## Please read

This is general information. It is not legal, tax, financial, investment, medical, or safety advice. Laws, prices, and products change, so check anything important with the source or a licensed professional. The original chapters were drafted with AI help and were not fact-checked line by line. Chapter 63 is a reading list for adults, marked 18+.

No company paid to be listed. Product names belong to their owners.

## License

- **The book and the data:** [Creative Commons Attribution-ShareAlike 4.0](LICENSE). Use it for anything, including paid work. Give credit, say what you changed, and share your version of the text under the same license.
- **Templates and scripts:** [MIT](LICENSE-CODE). Use them anywhere and keep the notice.

Suggested credit: "Tactical Tool Belt by Phil M Spin (Vipelex LLC), licensed CC BY-SA 4.0."

More from Vipelex: [vipelex.com](https://vipelex.com) and [blog.vipelex.com](https://blog.vipelex.com).
