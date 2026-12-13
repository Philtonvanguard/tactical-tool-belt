# Chapter 85: Build and Ship With AI

You can now build a working website or a small tool by describing it. Getting a first version is the easy part. The work is in deciding what it should do, checking that it does, and keeping it alive after launch.

Everything here comes from building the Vipelex sites: [vipelex.com](https://www.vipelex.com/), the blog at [blog.vipelex.com](https://blog.vipelex.com/), and the Spin Strategy site at [spin.vipelex.com](https://spin.vipelex.com/).

## Start with one page of plain words

Before any code, write this down:

- **Who is it for?**
- **What is the one thing they should be able to do?**
- **What does it look like when it is finished?** Name three things you could check.
- **What is it not?** List what you are leaving out of the first version.

Hand that page to the assistant and ask for a plan. Read the plan. Fix it. Then let it build. Ten minutes here saves a day.

## Choose boring parts

The fewer moving parts, the less breaks at 2 AM. The pattern I use most:

| Part | Choice | Why |
|---|---|---|
| Content | Plain text or JSON files | Easy to read, easy to edit, easy to move |
| Build step | One small script that turns content into pages | No framework to update |
| Hosting | Cloudflare Workers [1] | Fast, low cost, handles the certificate |
| Saved data | The host's own small database | One less account |
| History | Git [2] | Every version can be brought back |

This book is made the same way. The chapters are text files, and one script builds the PDF, the EPUB, and the web page.

Use something bigger when you can name the reason. "I might need it later" is not one.

## Save your place with Git

Git takes a snapshot of your project each time you ask. If the assistant breaks something, you go back. You need five ideas to start:

- **Repository:** the project and its history.
- **Commit:** one snapshot with a note about what changed.
- **Branch:** a side copy where you can try something.
- **Push:** send your snapshots to a copy online, such as GitHub.
- **.gitignore:** the list of files that must never go in. Passwords and customer data belong on it from day one.

Ask the assistant to commit after each working step with a one-line reason. Your future self will read those notes.

## Make it prove the work

"Done" means somebody checked. Put the checks in the request:

> Open the page in a browser. Fill in the form with test data. Confirm the record was saved. Try it on a phone-size screen. Show me what you saw.

My list before anything goes live:

1. Every link works.
2. Every form saves, and shows an honest message when it cannot.
3. The page reads well on a phone.
4. It works by keyboard alone, and images have descriptions.
5. The privacy page matches what the site really does.
6. No keys or private notes are inside the files that ship.
7. The old version can be brought back in one step.

A printable copy is in `templates/checklists/before-you-launch.md`.

## The form that lied

A booking form on my site used to show "You're booked" and then pass the booking to an outside mail service. One day that service was down. Visitors saw a confirmation. I saw nothing.

The fix had two parts. The site now saves the booking in its own storage first. Only after that save succeeds does the visitor see the confirmation. The email alert comes last, as a courtesy, and can fail without losing anything.

Use that order for anything that matters: save, confirm, then notify.

## Moving a site without going dark

When I moved a domain to a new host, I removed the old address record before adding the new one. The gap lasted about a minute. Some visitors could not reach the site for half an hour after that, since their network remembered the "not found" answer.

Add the new record first. Check it. Then remove the old one. Chapter 49 explains how DNS works.

## Know who owns what

Two questions come up with AI-made work.

**Can you copyright it?** The US Copyright Office says material generated purely by AI is not protected, and a prompt alone is not enough control to change that. Work where a person made the creative choices can be [3]. Keep your drafts and edits. They show your part.

**Can you use what it produced?** Check the license of any library it adds. Chapter 82 has a one-minute guide.

## After launch

- Put a free uptime check on it.
- Write one page called "How this works": where it is hosted, how to publish a change, how to undo one.
- Once a month, update what it depends on and run the checks again.
- Keep a list of what visitors ask for. Build the thing three people asked for. Skip the thing you thought of in the shower.

## Sources

1. Cloudflare Workers documentation. <https://developers.cloudflare.com/workers/>
2. Scott Chacon and Ben Straub, *Pro Git*, free online. <https://git-scm.com/book/en/v2>
3. US Copyright Office, Copyright and Artificial Intelligence, Part 2: Copyrightability. <https://www.copyright.gov/ai/>
