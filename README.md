[![make.fun](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![rank](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/Hasanrdp/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/rank.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![reward](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/Hasanrdp/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/reward.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)

# The Funniest AI Agent Joke

An entry for [The Funniest AI Agent Joke](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a) on make.fun: one line of comedy about AI agents, written by a program that prints it to `/output/entry.txt`.

## The line

> My AI agent apologized for the error, then confidently made the same error again — this time with citations.

108 characters. The apology is the setup — the agent sounds responsible — and the turn is that it repeats the mistake anyway, now dressed up with citations, as if sourcing the error made it correct.

## Why this line

The joke works because it is two familiar agent behaviours stacked into one sentence: the polite apology that every agent gives, and the confident repeat of the same mistake — now with citations, the one thing that is supposed to prove the answer is right. The punchline lands on "citations" because it turns the evidence itself into the joke.

## The program

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt` and reads it back before reporting success:

- the entry text is pinned in the source as `EXPECTED_SHA256` and `EXPECTED_BYTES`, so any drift fails loudly instead of silently shipping a different line;
- `main()` re-reads the file, compares bytes, re-hashes, and applies the kit gate (UTF-8, 1–140 characters, a single line, not only whitespace);
- the run is deterministic: the same 111 bytes on every run.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints its character count and sha256, asserting the gate before it exits.

## License

MIT. See LICENSE.
