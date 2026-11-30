"""The One-Liner Room: Funniest Programmer Joke.

Writes exactly one programmer joke, one line, to /output/entry.txt.

The joke is a fixed string: no network, no clock, no randomness, so every
run produces byte-identical output. The gate requires 1-140 characters of
UTF-8 text that is not only whitespace; the joke is 87 characters, one line,
no trailing newline, so the file holds exactly the joke and nothing else.
"""

import os

# The joke. Chosen from three candidates (see NOTES.md) because its laugh
# lands on the last three words: a reasonable-sounding setup about resolving
# a merge conflict flips into letting production settle it.
JOKE = (
    "I resolved the merge conflict by accepting both versions "
    "and letting production decide."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit("joke must be 1-140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("joke must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
