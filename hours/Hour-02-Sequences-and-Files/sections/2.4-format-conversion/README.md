# 2.4 Converting Between Formats

**Goal:** Convert files in a single call.

Because every format becomes the same SeqRecord in memory, conversion is one line. (Template — point it at a real GenBank file you fetch in Hour 3.)

```python
from Bio import SeqIO
# Template (needs a real .gb file, e.g. downloaded in Hour 3):
# n = SeqIO.convert("input.gb", "genbank", "output.fasta", "fasta")
# print("converted", n, "records")
print("SeqIO.convert(src, src_fmt, dst, dst_fmt) -> number of records")
```

> Full runnable version: [`../../hour2_sequences_and_files.ipynb`](../../hour2_sequences_and_files.ipynb)
