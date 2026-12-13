# Chapter 87: The Newer Tools

Earlier chapters list hundreds of tools. This one is shorter. It shows how a small company puts a few of them together, and how to choose when ten products claim to do the same job.

## What I run at Vipelex

The full list is public at [blog.vipelex.com/tools](https://blog.vipelex.com/tools/) and in Appendix A. I am not sponsored by any of these companies.

| Job | What I use | Another way to do it |
|---|---|---|
| Thinking, writing, planning | Claude, ChatGPT, Gemini | Open WebUI with a local model |
| Building sites and tools | Claude Code | OpenAI Codex, Gemini CLI |
| Connecting apps to the assistant | MCP connectors, Composio | One small script per app |
| Automation between apps | n8n | Make, Zapier |
| Private, offline AI | Ollama | LM Studio |
| Taking payments | Stripe | Square, PayPal |
| Customer records | Twenty, SuiteDash | HubSpot free plan, a spreadsheet |
| Bookkeeping | GnuCash, Firefly III | QuickBooks, Xero |
| Website hosting | Cloudflare Workers | Render, Netlify |
| Code and file history | GitHub | GitLab, Codeberg |
| Video calls | Jitsi Meet | Zoom, Google Meet |
| Passwords | A password manager from chapter 28 | Bitwarden, 1Password |
| Video made from code | Remotion | HyperFrames |
| Site analytics | Matomo, Google Analytics | Plausible |

Nobody needs all of this on day one. A new business needs a way to be found, a way to be paid, a way to write things down, and a backup.

## How to choose one

Ask these in order. Stop at the first "no".

1. **Do I have the problem this week?** A tool for a problem you might have someday is a hobby.
2. **Does something I already pay for do it?** Most people use a small part of each tool they own.
3. **Can I get my data out?** Find the export button before you put anything in.
4. **What does it cost at ten times my size?** Read the next two pricing tiers.
5. **Who runs it if I am away for two weeks?** Self-hosting is free the way a puppy is free.
6. **What happens if the company closes?** Write down the replacement now.

## Self-host or pay?

| Self-host when | Pay when |
|---|---|
| The data is sensitive and you can keep it updated | An hour of downtime costs you more than a year of the fee |
| You enjoy the upkeep | Nobody on the team will patch it |
| The paid version charges per person and you are growing | It touches money, email delivery, or identity |

Email delivery is the classic trap. Running your own server is possible. Getting the rest of the world to trust it takes months (chapter 78).

## Try before you commit

1. Give the trial two weeks and one real job.
2. Write down the old way's time and the new way's time.
3. Put the cancel date on your calendar the day you sign up.
4. At the end, keep it, cancel it, or name exactly what you still need to see.

One tool in, one tool out is a good house rule. Before you add a tool, name the one it replaces.

## The assistants change monthly

The names in this chapter will age faster than anything else in the book. What stays true:

- Keep your instructions, notes, and procedures in plain text files you own. They move to the next assistant in an afternoon.
- Judge a new model on three jobs you really do, not on a chart.
- Use a smaller, cheaper model for sorting and short summaries. Save the best one for planning, code, and anything a client will see.
- When something stops working, check whether the tool changed before you blame your prompt.

## Sources

1. Vipelex tool list. <https://blog.vipelex.com/tools/>
2. n8n. <https://n8n.io/>
3. Composio. <https://composio.dev/>
4. Ollama. <https://docs.ollama.com/>
5. Twenty. <https://github.com/twentyhq/twenty>
6. Remotion. <https://www.remotion.dev/>
7. Cloudflare Workers. <https://developers.cloudflare.com/workers/>
