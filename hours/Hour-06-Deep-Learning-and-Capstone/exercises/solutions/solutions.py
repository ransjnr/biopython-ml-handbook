"""Hour 6 — solutions / starters."""
import numpy as np
from Bio import SeqIO
from bioml.encoders import one_hot_batch

# 2
seqs = [str(r.seq) for r in SeqIO.parse("data/sample/promoters.fasta", "fasta")]
X = one_hot_batch(seqs, length=max(len(s) for s in seqs))
print("CNN input shape:", X.shape)   # (n, length, 4)

# 1, 3, 4, 5 -> see projects/ for full capstone pipelines.
