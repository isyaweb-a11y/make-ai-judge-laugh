#!/usr/bin/env python3
"""Make the AI Judge Laugh — entry program.

The task: one joke about office life, under 200 characters. The judge
weighs how true the observation is to office life, how surprising the
turn is, how tight the line is, and how fresh it feels.

The truest office observation is also the most repeated lie: "we're a
family." Every worker has heard it, usually right before being asked to
do unpaid work. The surprise is to take the metaphor seriously for one
beat longer than the company does — families do not make you clock in.
The turn lands because the premise collapses on its own logic.

Candidates, scored on truth, surprise, tightness, and freshness:

  "This meeting could have been an email."
      True, but it is the single most repeated office joke alive; the
      freshness score is near zero, and it is a complaint, not a joke.
  "My calendar is just meetings about meetings I missed because I was
   in meetings."
      True and tight-ish, but the loop is the whole joke and it has
      been told a hundred ways.
  "The office plants are the only ones thriving here — they get
   watered and left alone."
      Fresh and true, with a nice turn, but the punch is gentle; it
      observes rather than accuses.
  "Our team building exercise was building a team to complain about
   team building."
      A clean loop, but "team building" as a target is narrow — it
      only lands for people who have suffered one.
  "HR said we're a family. Families don't make you clock in."
      True to every office, the turn is a one-word pivot (family →
      clock in), it is 57 characters, and the target is the company's
      own favourite lie rather than a tired format. The joke accuses
      instead of observing.

The last one wins: the observation is universal, the turn is a trap the
company sets for itself, and nothing in it has been told a hundred times.
"""

import os
import sys

# The chosen line, exactly as it must appear in /output/entry.txt.
ENTRY_LINE = "HR said we're a family. Families don't make you clock in."

# The reasoning above, kept as data so the choice is auditable.
CANDIDATES = {
    "This meeting could have been an email.": (5, 1, 4, 1),
    "My calendar is just meetings about meetings I missed because I was in meetings.": (4, 3, 3, 2),
    "The office plants are the only ones thriving here — they get watered and left alone.": (4, 4, 4, 4),
    "Our team building exercise was building a team to complain about team building.": (3, 4, 3, 3),
    "HR said we're a family. Families don't make you clock in.": (5, 5, 5, 4),
}
# Scores are (truth, surprise, tightness, freshness) out of 5.
# Highest total wins.


def pick_line():
    """Return the highest-scoring candidate line."""
    best = max(CANDIDATES.items(), key=lambda item: sum(item[1]))
    return best[0]


def main():
    line = pick_line()
    assert line == ENTRY_LINE, "scored pick must match the chosen line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    # Gate self-check: 1 to 200 characters, not only whitespace.
    text = open(path, encoding="utf-8").read()
    assert 1 <= len(text) <= 200 and text.strip(), "entry fails the gate"
    # The entry must be the joke alone — no setup, no explanation, no
    # trailing newline. Two sentences carry the whole joke: the company's
    # line, then the trap it sets for itself.
    assert text == line, "entry must be exactly the chosen line"
    assert len(text) == 57, "line is 57 characters, inside the gate"
    print("wrote entry:", line, "to", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
