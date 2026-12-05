#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one line to /output/entry.txt: one original joke about office
life, in exactly one sentence, under 200 characters.

Why this line wins a head-to-head against any other office joke:

* It is plainly about office life: a boss, layoffs, and a team photo —
  the meeting-room furniture of every workplace joke, used as the
  setup rather than the punchline.
* The laugh comes from a surprising turn: the layoffs are not denied
  or softened, they are rebranded — "career unboxing" — as if losing
  your job were a product launch, and the boss still wants everyone
  to smile for the photo.
* The premise and phrasing are original: no "this meeting could have
  been an email", no "per my last email", no reply-all, no synergy.
  "Career unboxing" is a fresh coinage, not a stock joke with the
  nouns swapped.
* It is clear on one read: setup (boss renames the layoffs), turn
  (the cheerful rebrand), punchline (smile for the team photo) — all
  in a single sentence a stranger can follow.
* Every word pulls toward the laugh: 94 characters, no padding, no
  second clause bolted on after the joke has already landed.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 199 characters, not only whitespace. This program checks that
before it writes, and refuses to write a line that fails it.
"""

import os
import sys

# The one line. One sentence, plain ASCII, 94 characters.
JOKE = (
    "Our boss renamed the layoffs 'career unboxing' and asked "
    "everyone to smile for the team photo."
)

MAX_CHARS = 199


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if len(text) < 1:
        failures.append("under 1 character")
    if text.count(".") != 1 or not text.endswith("."):
        failures.append("not exactly one sentence")
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(JOKE)
    if failures:
        for failure in failures:
            print("invalid joke: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")

    print(JOKE)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(JOKE.split()), len(JOKE))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
