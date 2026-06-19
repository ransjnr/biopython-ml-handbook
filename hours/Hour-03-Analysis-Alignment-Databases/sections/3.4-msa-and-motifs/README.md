# 3.4 Multiple Alignment & Motifs

**Goal:** Find conserved patterns (runs offline).

Conserved columns mark important sites; recurring short patterns are **motifs**. Tip: view alignments in **Jalview**.

```python
from Bio import motifs
from Bio.Seq import Seq
instances = [Seq("TACAA"), Seq("TACGC"), Seq("TACAC"), Seq("TACCC")]
m = motifs.create(instances)
print(m.counts)
print("consensus:", m.consensus)
```

> Full runnable version: [`../../hour3_analysis_alignment.ipynb`](../../hour3_analysis_alignment.ipynb)
