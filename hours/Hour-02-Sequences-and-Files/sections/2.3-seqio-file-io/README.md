# 2.3 Reading & Writing with SeqIO

**Goal:** Turn files into objects and back.

`SeqIO.parse()` reads many records (iterator); `SeqIO.read()` reads one; `SeqIO.write()` saves. We use the bundled `data/sample/example.fasta`.

```python
from Bio import SeqIO

for rec in SeqIO.parse("data/sample/example.fasta", "fasta"):
    print(rec.id, "->", len(rec), "bp")

# Materialise to a list if you need to reuse the records:
records = list(SeqIO.parse("data/sample/example.fasta", "fasta"))
print("loaded", len(records), "records")
```

> Full runnable version: [`../../hour2_sequences_and_files.ipynb`](../../hour2_sequences_and_files.ipynb)
