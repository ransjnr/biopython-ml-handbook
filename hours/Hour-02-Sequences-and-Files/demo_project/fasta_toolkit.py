#!/usr/bin/env python3
"""Hour 2 demo project: a small FASTA summary toolkit."""
import sys
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction


def summarise(path):
    records = list(SeqIO.parse(path, "fasta"))
    print(f"File: {path}  |  {len(records)} sequences\n")
    print(f"{'ID':<20}{'Length':>8}{'GC%':>8}")
    print("-" * 36)
    for rec in records:
        print(f"{rec.id:<20}{len(rec):>8}{gc_fraction(rec.seq)*100:>7.1f}")
    if records:
        longest = max(records, key=len)
        shortest = min(records, key=len)
        print(f"\nLongest : {longest.id} ({len(longest)} bp)")
        print(f"Shortest: {shortest.id} ({len(shortest)} bp)")
    return records


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "data/sample/promoters.fasta"
    summarise(path)
