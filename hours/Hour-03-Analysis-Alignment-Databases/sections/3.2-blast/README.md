# 3.2 Searching for Relatives with BLAST

**Goal:** Find similar sequences in NCBI's database.

⚠️ Needs internet; can take a minute or two. The **e-value** measures chance similarity — smaller is better.

```python
from Bio.Blast import NCBIWWW, NCBIXML
query = "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"
result = NCBIWWW.qblast("blastn", "nt", query)
blast_record = NCBIXML.read(result)
for alignment in blast_record.alignments[:3]:
    hsp = alignment.hsps[0]
    print(alignment.title[:60], "| e-value:", f"{hsp.expect:.1e}")
```

> Full runnable version: [`../../hour3_analysis_alignment.ipynb`](../../hour3_analysis_alignment.ipynb)
