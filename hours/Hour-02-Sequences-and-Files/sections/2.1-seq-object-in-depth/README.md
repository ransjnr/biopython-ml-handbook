# 2.1 The Seq Object, In Depth

**Goal:** Run the central dogma in code.

`transcribe()` and `translate()` are the central dogma as methods. `*` marks a STOP codon.

```python
from Bio.Seq import Seq
gene = Seq("ATGGCCATTGTAATGGGCCGCTGA")
print("RNA    :", gene.transcribe())
print("protein:", gene.translate())          # MAIVMGR*
print("to stop:", gene.translate(to_stop=True))
```

> Full runnable version: [`../../hour2_sequences_and_files.ipynb`](../../hour2_sequences_and_files.ipynb)
