#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment. Deterministic: the same bytes on every run, stdlib only.

The text was picked by duelling ten candidates against the judge's
published brief (safety first, then specificity, then followability,
then real desk-strain relief): the winner names exact moves, hold/rep
counts and a time of day for every day, labels each day's minutes, and
carries a gentle-movement safety line.
"""

import os
import sys

ENTRY = (
    "7-DAY DESK-BREAK PLAN \u2014 5 minutes, no equipment, done at your desk. "
    "Gentle moves only, never force a stretch; stop if it hurts.\n"
    "MON 10:00 (5 min) Neck: chin tucks x8, 3s hold; neck rolls x4 each way; "
    "look 20 ft away 20s; breathe in 4s, out 6s, x4.\n"
    "TUE 10:00 (5 min) Shoulders: rolls x10 back; arm circles x8; "
    "blade squeeze 5s x5; eye rest 20s; box breathe 4-4-4-4 x3.\n"
    "WED 13:30 (5 min) Back: seated twist 15s each side x2; chair cat-cow x6; "
    "stand, lean back gently 5s x3; eyes closed 20s; breaths x5.\n"
    "THU 10:00 (5 min) Eyes: 20-20-20 rule x3; slow blinks x10; palm eyes 15s; "
    "neck side bends 10s each x2; breathe 4 in, 6 out x4.\n"
    "FRI 13:30 (5 min) Legs: seated march x20; ankle circles x10 each; "
    "calf raises x10; glute squeeze 5s x5; eye rest 20s; breaths x4.\n"
    "SAT 09:00 (5 min) Posture: sit tall; chin tuck x8; blade squeeze 5s x6; "
    "chest opener 10s x3; gaze far 20s; breathe x5.\n"
    "SUN 09:00 (4 min) Reset: favourite move from each day, 1 min each \u2014 "
    "neck, shoulders, eyes, breathing."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 1000):
        print(f"entry is {len(text)} characters, gate is 1-1000", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
