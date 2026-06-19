# 3.3 Pairwise Alignment

**Goal:** Compare two sequences letter by letter (runs offline).

`PairwiseAligner` slides sequences against each other, inserting gaps so matches line up. Like *diffing two drafts* of an essay.

```python
from Bio import Align
aligner = Align.PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 1.0
aligner.mismatch_score = -1.0
aligner.gap_score = -2.0

alignments = aligner.align("GATTACA", "GCATGCU")
best = alignments[0]
print("score:", best.score)
print(best)
```

> Full runnable version: [`../../hour3_analysis_alignment.ipynb`](../../hour3_analysis_alignment.ipynb)
