# Chapter 84: Run AI on Your Own Computer

Not every job should go to someone else's server. Client calls, contracts, and health notes are good reasons to keep the work on your own machine. The models you can run at home are smaller than the paid ones. For plain jobs, they are good enough.

## When local makes sense

| Choose local when | Choose a hosted model when |
|---|---|
| The material is private | The problem is hard and needs the best model |
| You will run it thousands of times | You need it a few times a day |
| You want it to work offline | You need it on your phone |
| You want no monthly bill | Your computer is more than a few years old |

I use both. Private, repetitive work stays local. Writing code and planning go to a hosted model.

## The pieces

**Ollama** downloads and runs open models with one command [1]. It is the simplest place to start on Windows, Mac, or Linux.

**A model.** Models come in sizes, counted in billions of parameters. A rough guide: a computer with 8 GB of graphics memory handles models around 4 to 8 billion well. Without a graphics card, they still run, only slowly.

**An app that uses it.** Many tools can point at Ollama in place of a paid service. Look for a setting called "OpenAI-compatible" or "base URL".

```
ollama pull gemma3:4b
ollama run gemma3:4b "Summarize this in three bullets: ..."
```

By default Ollama answers only to programs on your own computer. Leave it that way. Opening it to your network means anyone on that network can use it.

## Job one: meeting notes that never leave the building

Meetily is an open source note taker that records the call from your own computer, writes the transcript, and drafts a summary with a local model [2]. No bot joins the call, and it works with any call you take in a browser.

**Ask first.** Some US states require every person on a call to agree before you record. Many countries do too. Put one line in your booking form, and say it out loud at the start. Chapter 40 covers laws in general. Confirm your own state's rule before the first recording.

## Job two: turn speech into text

Whisper is the open speech recognition model behind a lot of transcription tools [3]. Its code is free [4], and faster versions exist for ordinary computers [5].

What I learned using it on my own videos:

- The words are very good. The timing is less good. The start and end of a word can be off by a few tenths of a second.
- If you cut video by those times, you will clip words. Move each cut to the nearest silence.
- Check the last word of any recording by ear. That is where the timing slips most.
- Names come out wrong. Keep a list of your own names and products and correct against it. Dictation kept turning Brizy, a site builder I used, into "Prizy".

## Job three: sort and name files

I built a small program called AutoSorter that tidies a messy folder by type and date [6]. It works with no AI at all. If you connect a local model, it can suggest better file names. Nothing leaves the computer.

The design rule is worth copying: do the job with plain code first, and let the model improve it. If the model is off, the tool still works.

## Keep the promise you made

"It runs locally" is only true if every step does. Check three things:

1. **Telemetry.** Many free tools report usage by default. Search the settings for an off switch.
2. **The summary step.** Some apps transcribe at home and then send the text to a hosted model for the summary.
3. **Backup folders.** A private file saved inside a synced cloud folder is no longer only on your computer.

## Sources

1. Ollama documentation. <https://docs.ollama.com/>
2. Meetily. <https://github.com/Zackriya-Solutions/meetily>
3. Alec Radford and others, Robust Speech Recognition via Large-Scale Weak Supervision, 2022. <https://arxiv.org/abs/2212.04356>
4. OpenAI Whisper source code. <https://github.com/openai/whisper>
5. faster-whisper. <https://github.com/SYSTRAN/faster-whisper>
6. AutoSorter. <https://github.com/Philtonvanguard/vipelex-autosorter>
