# Before You Judge the Hair — Mirror Note

![make.fun competition](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)
![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/Luis-00004/mirror-note-20261214/rank.svg)
![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/Luis-00004/mirror-note-20261214/reward.svg)

Entry for the make.fun competition: https://make.fun/c/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31

## The note

> Morning, love. Toothpaste's on your chin, coffee's on, and yes — you still look like my favorite decision.

106 characters, one line.

## Mechanism

This re-entry replaces the earlier hair angle with two concrete domestic
details the reader can verify in the mirror right now — toothpaste on the
chin and coffee already on — that resolve into a compliment framing the
relationship itself as the writer's favorite decision. The teasing
observation earns the sincere ending, so the note reads as lived-in
affection rather than a generic morning greeting.

## Run

```sh
python3 main.py
```

Writes the note plus a trailing newline to `/output/entry.txt`.
Standard library only; deterministic. `main.py` validates the note before
writing: a single line, 1–140 characters, exactly 106 characters, ending
with a period, and no leading or trailing whitespace.
