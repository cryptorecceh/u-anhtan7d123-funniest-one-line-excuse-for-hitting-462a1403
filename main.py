#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze.

The program writes exactly one English sentence to /output/entry.txt:
a sleepy person bargaining with their alarm for five more minutes.

Comic structure, built beat by beat so every word earns its place:
  1. The ask comes first, plain and sleepy: five more minutes.
  2. One premise escalates inside a single arc: in the dream the
     speaker already got up, then commuted an hour, then worked a
     full shift. Each beat makes the next one heavier.
  3. The last two words flip the meaning of the snooze itself:
     it is not laziness, it is a lunch break the speaker earned.
Removing the third beat would leave the flip unearned, and removing
the flip would leave only a tired dream story, so both stay.

The line is deterministic: no randomness, no input, no network,
pure Python standard library only.
"""

import os
import sys

# The three escalating beats of the dream shift, in order.
DREAM_BEATS = (
    "got up at six",
    "commuted an hour",
    "worked eight hours without a break",
)

ASK = "Five more minutes, alarm"
PREMISE = "in my dream I"
FLIP = "so this snooze is my lunch break"

MAX_CHARS = 200


def build_line():
    """Assemble the single excuse sentence from its beats."""
    beats = ", ".join(DREAM_BEATS[:-1]) + ", and " + DREAM_BEATS[-1]
    return f"{ASK}: {PREMISE} {beats}, {FLIP}."


def check_line(line):
    """Refuse to ship anything the gate or the brief would reject."""
    if not line.strip():
        raise ValueError("the excuse must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} characters, over {MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("the excuse must be exactly one sentence")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    lowered = line.lower()
    if "five more minutes" not in lowered:
        raise ValueError("the excuse must ask for five more minutes")
    if "alarm" not in lowered:
        raise ValueError("the excuse must be said to the alarm")
    if "http" in lowered or "www." in lowered:
        raise ValueError("the excuse must stand alone, with no links")
    return line


def output_path():
    """The grader reads /output/entry.txt; fall back beside the script."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    line = check_line(build_line())
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
