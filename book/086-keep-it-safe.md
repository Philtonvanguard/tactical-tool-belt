# Chapter 86: Keep It Safe

An assistant with access to your files and accounts is like a fast new hire with a full set of keys. Most days it helps. You still decide which doors the keys open, and you still lock up at night.

## Secrets

A secret is anything that lets someone act as you: passwords, API keys, tokens, recovery codes.

1. **Keep them in a password manager.** Chapter 28 compares several.
2. **Never paste one into a chat.** Put it in the app's settings or an environment variable, and type it in yourself.
3. **Never save one in a project folder that gets shared.** GitHub scans public projects for known key formats, since so many people make this mistake [1].
4. **Make one key per tool,** with the smallest permission that works.
5. **If one leaks, replace it.** Deleting the message is not enough. Assume it was copied.

Before you share any project, scan it. Gitleaks is a free tool that looks through files and history for keys [2]. History matters. A key you deleted last month is still in last month's snapshot.

This book's own build script has a small version of that check. It stops the build if it finds something shaped like a key.

## What an assistant may do

Anthropic's documentation describes three kinds of rules for Claude Code: allow, ask, and deny [3]. A short policy I would give any small business:

| Always allowed | Ask each time | Never |
|---|---|---|
| Read the project folder | Install software | Enter passwords |
| Edit files that are under version control | Send, post, or publish | Move money |
| Run tests | Delete anything | Turn off security tools |
| Write reports | Change account settings | Approve its own requests |

Text in an instruction file is a request. For rules that must hold, use the permission settings or a hook, which is a small program that runs before each action and can refuse it [4].

## Other people's words

Anything the assistant reads from outside can carry hidden instructions. OWASP lists this first among the risks for AI applications [5]. Chapter 81 covers the habit that helps: treat outside text as information, and keep a person's approval on every action that sends, pays, or deletes.

## A way to stop everything

You should be able to stop every AI tool on your computer in one move, without hunting through windows. I built a small tray program for that. One click ends the AI programs that are running. While the stop is on, it also refuses new actions from my coding agent.

You do not need my tool. You need an answer to the question: how would I stop it right now? Write the steps on paper. For most people it is three lines: close the app, turn off the connection, change the key.

A tool like that is a seat belt. It reduces harm after something goes wrong. It does not make careless driving safe.

## Backups

The simple rule is 3-2-1: three copies, on two kinds of storage, with one kept somewhere else [6].

Then test them. This is the lesson I paid for. A weekly backup at my company once produced a zip file that opened without any error. It held about a third of the files it should have. The program had stopped partway and left a file that looked fine.

Since then, a backup is not finished until three things are true:

1. The number of files inside is close to last week's.
2. The log shows an end, not only a beginning.
3. Once in a while, one file is restored and opened.

## The monthly check

Set aside thirty minutes.

- Updates installed on every computer and phone.
- Two-factor login on email, bank, domain registrar, and GitHub. Email first, since it can reset the rest.
- Old app connections removed (chapter 81).
- Browser extensions you do not use removed. They can read every page you open.
- Keys older than a year replaced.
- One backup restored.

The list is in `templates/checklists/monthly-security.md`. CISA keeps plain guidance for small businesses if you want to go further [7].

## If something goes wrong

1. **Stop it.** Disconnect the device or turn off the integration.
2. **Protect email first.** Change that password from a different device and sign out all sessions.
3. **Replace the keys** the affected tool could reach.
4. **Write down times and facts** while you remember them.
5. **Tell the people affected.** Many places have laws about when you must. Ask an attorney early.

## Sources

1. GitHub Docs, About secret scanning. <https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning>
2. Gitleaks. <https://github.com/gitleaks/gitleaks>
3. Anthropic, Configure permissions. <https://code.claude.com/docs/en/permissions>
4. Anthropic, Hooks reference. <https://code.claude.com/docs/en/hooks>
5. OWASP GenAI Security Project, Top 10 for LLM Applications. <https://genai.owasp.org/llm-top-10/>
6. CISA, Data Backup Options. <https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf>
7. CISA, Back up business data. <https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data>
