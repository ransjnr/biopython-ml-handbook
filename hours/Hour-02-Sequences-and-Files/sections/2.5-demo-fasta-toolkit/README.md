# 2.5 Demo: FASTA Toolkit

**Goal:** Summarise any multi-sequence FASTA.

Count records and report length + GC% per sequence — the seed of the Hour 4 dataset builder.

```python
from bioml import summarise_fasta
records = summarise_fasta("data/sample/promoters.fasta")
```

> Full runnable version: [`../../hour2_sequences_and_files.ipynb`](../../hour2_sequences_and_files.ipynb)
