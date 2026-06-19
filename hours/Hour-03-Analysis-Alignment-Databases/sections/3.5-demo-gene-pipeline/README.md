# 3.5 Demo: Fetch-and-Analyse Pipeline

**Goal:** Chain fetch + analyse into one loop.

A reusable template: a `fetch` helper + an analysis helper + a clear result.

```python
# See demo_project/gene_pipeline.py for the full script (needs internet).
from Bio import Align
aligner = Align.PairwiseAligner(); aligner.mode = "global"
print("offline demo score:", aligner.score("ACGTACGT", "ACGAACGT"))
```

> Full runnable version: [`../../hour3_analysis_alignment.ipynb`](../../hour3_analysis_alignment.ipynb)
