# 4.2 Encoding Sequences as Numbers

**Goal:** Compare one-hot and k-mer encodings.

**One-hot** keeps position (shape L×4) — great for CNNs. **k-mer counts** give a fixed-length vector for any sequence — great for Random Forests.

```python
from bioml.encoders import one_hot, kmer_vector, all_kmers

print("one-hot of ACGT:\n", one_hot("ACGT"))
vec = kmer_vector("ATGCGATGC", k=2)
print("\nk-mer vector length:", len(vec), "(= 4**2)")
print("non-zero 2-mers:",
      [(km, int(c)) for km, c in zip(all_kmers(2), vec) if c])
```

> Full runnable version: [`../../hour4_features_for_ml.ipynb`](../../hour4_features_for_ml.ipynb)
