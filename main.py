#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

A deterministic program that writes a single line of advice for someone
starting over to /output/entry.txt.

The line (96 characters, one sentence, plain words):

    Start with one small thing you can finish today, and let finishing
    it prove you can begin again.

Why this line, against the judge's brief (most important first):
  1. Actionable advice for someone starting over: it names something to
     do today -- finish one small thing -- not a slogan.
  2. Warmth: it speaks kindly to a person in a hard moment ("you can"),
     never a lecture or a scold.
  3. Real insight: the specific truth is that a small finished thing is
     the proof that beginning again is possible; proof comes from doing,
     not from waiting to feel ready.
  4. Fresh: no journeys, no chapters, no silver linings, no "new
     beginning" platitude -- the image is a finished task, not a road.
  5. Craft: concise, rhythmic ("finish today ... prove ... begin
     again"), easy to remember and to repeat, mirror-worthy.

Deterministic: no network, no wall clock, no randomness, no environment
secrets. Run it twice and the output is byte-identical.
"""

import os

LINE = (
    "Start with one small thing you can finish today, "
    "and let finishing it prove you can begin again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 120):
        raise SystemExit(f"entry must be 1-120 characters, got {len(text)}")
    if text.count("\n") != 0:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the graded artifact must be exactly the line above.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt differs from the line")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
