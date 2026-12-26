"""Umbrella excuse, third entry, puddle-retirement angle.

The joke here is bureaucratic rather than meteorological: the umbrella
does not describe a heroic last stand against the storm, it files for
early retirement. The puddle is cast as the employer making the offer,
which flips the usual blame-the-weather excuse into a workplace
negotiation the umbrella was apparently waiting for.

A hundred commutes of being shaken dry in the lobby gives the umbrella
a grievance history: opened wet, shaken out indoors, propped in a
corner to drip, then grabbed again the next grey morning. Against that
record, snapping in the rain reads less like failure and more like a
resignation letter delivered at the exact moment an exit appeared.

The closing phrase, the first honest exit, keeps the tone shameless.
The umbrella admits it wanted out; the puddle merely provided the
paperwork. One sentence, no apology, and the commuter is left holding
the handle of a former employee.

This script writes that single sentence to entry.txt inside the
directory named by the MAKEFUN_OUTPUT_DIR environment variable, using
only the Python standard library. Revision note: the sentence was kept
at exactly 142 characters, long enough for the grievance history to
land, short enough that the retirement punchline still arrives like a
door closing rather than a speech.

Second revision, thinking about the lobby detail: being shaken dry
indoors is the umbrella's least dignified recurring duty, performed
in front of coworkers, security guards, and a wet-floor sign. Naming
that ritual is what earns the word honest in the exit; without the
lobby, early retirement would sound lazy, but with it, the puddle's
offer reads like the first fair contract the umbrella was ever handed.
"""

import os
from pathlib import Path

TEXT = (
    "Blame the puddle; it offered me early retirement, and after a "
    "hundred commutes of being shaken dry in the lobby, I took the "
    "first honest exit."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
