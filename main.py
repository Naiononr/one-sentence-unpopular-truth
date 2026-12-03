#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- single-line truth writer.

Entry for the make.fun competition
``u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e``
("One Sentence, One Unpopular Truth").

The task: write one sentence -- a brutally honest, slightly unpopular
truth about everyday life, work or the internet that people quietly
agree with -- to ``/output/entry.txt``. The gate requires UTF-8 text
of 1 to 200 characters, not only white space.

The line
---------
    Most of your workday is spent looking busy enough that nobody
    notices you finished at lunch.

Why this line: it is brutally honest and genuinely unpopular, because
it accuses the reader, not the boss or the meeting -- it says you
already finished and then performed busyness for the rest of the day,
which is the thing people half know about themselves but rarely admit
out loud. It rings true instantly: almost anyone who works at a desk
recognises stretching a finished task to fill the afternoon. It is
fresh rather than recycled -- it does not repeat the tired
"meetings are pointless" or "the snooze button" lines the field will
be full of -- and it is tight enough to repeat from memory in plain
words, with no padding, no advice and no second sentence.

Determinism: the line is a fixed string. No clock, no randomness, no
network, no environment, no files read. Two runs write byte-identical
output.
"""

import os

LINE = (
    "Most of your workday is spent looking busy enough that nobody "
    "notices you finished at lunch."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 200):
        raise SystemExit(
            "line is %d characters, must be 1-200" % len(text)
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
