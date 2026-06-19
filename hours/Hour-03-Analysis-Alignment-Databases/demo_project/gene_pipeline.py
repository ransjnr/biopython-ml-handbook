#!/usr/bin/env python3
"""Hour 3 demo project: fetch from NCBI and align. Requires internet."""
import time
from Bio import Entrez, SeqIO, Align

Entrez.email = "you@example.com"   # <-- put YOUR email


def fetch(accession, fmt="fasta"):
    h = Entrez.efetch(db="nucleotide", id=accession, rettype=fmt, retmode="text")
    rec = SeqIO.read(h, fmt)
    h.close()
    time.sleep(0.4)                # be polite to NCBI
    return rec


def compare(rec_a, rec_b):
    aligner = Align.PairwiseAligner()
    aligner.mode = "global"
    score = aligner.score(rec_a.seq, rec_b.seq)
    print(f"{rec_a.id} vs {rec_b.id} -> alignment score = {score:.0f}")
    return score


if __name__ == "__main__":
    # Replace with two real, related accessions:
    a = fetch("NM_000518")   # human haemoglobin beta
    print(a.id, "|", a.description, "|", len(a), "bp")
    # b = fetch("NM_000519")
    # compare(a, b)
