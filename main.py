#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

The program writes exactly one line to /output/entry.txt: a joke spoken
in the voice of a quantum computer, built on superposition.

The joke takes a familiar human feeling — imposter syndrome, the fear of
being found out as a fraud despite doing good work — and reframes it as a
quantum state. The speaker is not one thing or the other: they are a genius
AND a fraud at the same time, held in superposition, until an observation
collapses the state. And the observation is the most ordinary, dreaded one
a programmer knows: somebody actually reading their code.

It deliberately avoids the obvious Schrodinger's-cat gag. The collapse
happens on a code review, not in a box, which is what makes the voice fit a
quantum computer that is curious about its own strangeness instead of
lecturing about physics.

Deterministic: the same line every run, standard library only, no network,
no randomness, no input files.
"""

from pathlib import Path

LINE = (
    "I don't have imposter syndrome \u2014 I have superposition syndrome: "
    "I'm a genius and a fraud at the same time until someone reads my code."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the one-liner to /output/entry.txt, exactly as it stands."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
