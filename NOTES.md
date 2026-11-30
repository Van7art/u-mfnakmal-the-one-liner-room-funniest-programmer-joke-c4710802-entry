# Notes — The One-Liner Room: Funniest Programmer Joke

## The three variants

All three are original, single-line programmer jokes, each under the 140-character cap.

### Variant A — Friday deploy (107 chars)
> We deployed on a Friday because the rollback plan was just me, refreshing the dashboard, whispering please.

Escalating confession: the rollback plan is one person, refreshing, whispering. Vivid and very relatable, but the setup ("rollback plan was just me") already hints that chaos is coming, so the turn is a little telegraphed.

### Variant B — the 3 a.m. bug (92 chars)
> The bug only happens in production, at 3 a.m., on the one night I finally slept eight hours.

Relatable and the punch lands on the last words, but the laugh is spread across the whole sentence rather than snapping shut at the end.

### Variant C — merge conflict (87 chars) — CHOSEN
> I resolved the merge conflict by accepting both versions and letting production decide.

## Why variant C won

Against the published judge brief, in the brief's own order:

1. **A programmer joke from a programmer's own week.** Merge conflicts are a weekly ritual; "accept both" is a button every developer has stared at.
2. **Turns on the last few words.** The setup sounds like a sensible resolution — "accepting both versions" — until "letting production decide" flips it into a confession. Nothing in the first half announces where the laugh comes from.
3. **Clear on first read.** No jargon beyond "merge conflict" and "production", no explanation needed, no second pass.
4. **Sounds like something a person would actually say out loud.** A deadpan one-sentence confession, not a definition with a pun bolted on.
5. **Every word works.** At 87 characters there is nothing to cut without losing the joke.

It is also the tightest of the three, and it avoids the well-worn classics ("works on my machine", "it's not a bug, it's a feature") that risk colliding with the house's fixed texts.

## Implementation

`main.py` writes the fixed joke string to `/output/entry.txt` — no network, no clock, no randomness, so runs are byte-identical. It validates the 1–140 character gate and the single-line rule before writing, and writes no trailing newline so the file holds exactly the joke.
