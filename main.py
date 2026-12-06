#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam - variant B.

Writes a four-line pitch for an original game to /output/entry.txt.
Deterministic: stdlib only, no randomness, no network, no time.
"""

import os

PITCH = """Name: The Inn That Sails at Night
Hook: Your family inn drifts with the tide, and every morning its twelve rooms have shuffled into a new floor plan while the tide keeps sliding them as you work.
Core loop: You wake at dawn, snatch the guest book, and race the rising tide through sliding corridors, matching each lost umbrella, key and wedding ring to its guest before its room floods or floats away.
Why replay: Every run deals 12 rooms from a 36-room deck with a new tide chart, so the pantry hides the cellar key one morning and floods the next; returning all 36 lost items fills the attic gallery and unlocks the inn's last secret."""

OUTPUT_NAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUTPUT_NAME), "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    # Best-effort copy to the repo root; never crash on a read-only repo.
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), OUTPUT_NAME), "w", encoding="utf-8") as f:
            f.write(PITCH + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
