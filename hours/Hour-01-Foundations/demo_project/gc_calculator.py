#!/usr/bin/env python3
"""Hour 1 demo project: a GC-content calculator."""
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction


def gc_content(sequence):
    """Return GC content of a DNA sequence as a percentage (0-100)."""
    s = str(sequence).upper()
    if not s:
        return 0.0
    return 100 * (s.count("G") + s.count("C")) / len(s)


if __name__ == "__main__":
    samples = ["ATGGCCATTGTAATGGGCCGCTAAAGGC", "GGGGGCCCCC", "ATATATATAT"]
    for s in samples:
        mine = gc_content(s)
        bio = gc_fraction(Seq(s)) * 100
        print(f"{s:<30} mine={mine:5.1f}%  biopython={bio:5.1f}%")
