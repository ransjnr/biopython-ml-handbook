# 4.5 Demo: Dataset Builder

**Goal:** One call -> clean, shuffled, model-ready table.

`make_dataset` de-duplicates, shuffles and reports class balance — good habits, automated. This is the input to Hour 5.

```python
from bioml.datasets import make_dataset
data = make_dataset([("data/sample/promoters.fasta", 1),
                     ("data/sample/non_promoters.fasta", 0)], k=3)
data.to_csv("data/processed/promoter_kmers.csv", index=False)
print("saved -> data/processed/promoter_kmers.csv")
```

> Full runnable version: [`../../hour4_features_for_ml.ipynb`](../../hour4_features_for_ml.ipynb)
