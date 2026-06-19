# 4.3 Building a Labelled Dataset

**Goal:** Assemble a table with pandas.

One row per sequence: id + feature columns + label. We use the bundled promoter / non-promoter sample FASTAs.

```python
from bioml.datasets import build_dataframe
import pandas as pd

pos = build_dataframe("data/sample/promoters.fasta", label=1, k=3)
neg = build_dataframe("data/sample/non_promoters.fasta", label=0, k=3)
data = pd.concat([pos, neg], ignore_index=True)
print(data.shape)
data.head()
```

> Full runnable version: [`../../hour4_features_for_ml.ipynb`](../../hour4_features_for_ml.ipynb)
