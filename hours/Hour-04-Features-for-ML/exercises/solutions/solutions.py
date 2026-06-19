"""Hour 4 — solutions."""
from bioml.encoders import one_hot, kmer_vector, all_kmers
from bioml.datasets import build_dataframe
import pandas as pd

# 1
print(one_hot("GATTACA").shape)   # (7, 4)

# 2
v1, v2 = kmer_vector("ATGC", 2), kmer_vector("ATGG", 2)
print([(k, int(a), int(b)) for k, a, b in zip(all_kmers(2), v1, v2) if a != b])

# 3
d = pd.concat([build_dataframe("data/sample/promoters.fasta", 1),
               build_dataframe("data/sample/non_promoters.fasta", 0)])
print(d["label"].value_counts())

# 4: leakage example -> duplicated/near-identical sequences split across train & test
#    let the model memorise instead of generalise -> de-duplicate first.
