"""Sequence utilities used throughout Hours 1-3 of the course."""
from __future__ import annotations
from Bio.Seq import Seq
from Bio import SeqIO

VALID_DNA = set("ACGT")


def gc_content(sequence) -> float:
    """Return GC content of a DNA sequence as a percentage (0-100)."""
    s = str(sequence).upper()
    if not s:
        return 0.0
    gc = s.count("G") + s.count("C")
    return 100.0 * gc / len(s)


def validate_dna(sequence) -> bool:
    """True if the sequence contains only A, C, G, T (case-insensitive)."""
    return set(str(sequence).upper()) <= VALID_DNA


def reverse_complement(sequence) -> str:
    """Return the reverse complement as a string."""
    return str(Seq(str(sequence)).reverse_complement())


def transcribe(sequence) -> str:
    """DNA -> RNA (T becomes U)."""
    return str(Seq(str(sequence)).transcribe())


def translate(sequence, to_stop: bool = False) -> str:
    """DNA/RNA -> protein. Set to_stop=True to stop at the first STOP codon."""
    return str(Seq(str(sequence)).translate(to_stop=to_stop))


def summarise_fasta(path: str):
    """Print a one-line summary (id, length, GC%) for every record in a FASTA."""
    records = list(SeqIO.parse(path, "fasta"))
    print(f"File: {path}  |  {len(records)} sequences\n")
    print(f"{'ID':<18}{'Length':>8}{'GC%':>8}")
    print("-" * 34)
    for rec in records:
        print(f"{rec.id:<18}{len(rec):>8}{gc_content(rec.seq):>7.1f}")
    return records


def sliding_window_gc(sequence, window: int = 100, step: int = 1):
    """Return (positions, gc_values) for a sliding-window GC scan."""
    s = str(sequence).upper()
    positions, values = [], []
    for i in range(0, len(s) - window + 1, step):
        positions.append(i)
        values.append(gc_content(s[i:i + window]))
    return positions, values
