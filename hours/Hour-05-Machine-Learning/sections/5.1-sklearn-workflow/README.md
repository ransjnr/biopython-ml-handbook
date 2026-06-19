# 5.1 The scikit-learn Workflow

**Goal:** Split data while preventing leakage.

Every sklearn model shares `fit` / `predict` / `score`. Keep a sacred test set. Always `stratify=y` for classification.

```python
import pandas as pd
from sklearn.model_selection import train_test_split

data = pd.read_csv("data/processed/promoter_kmers.csv")  # from Hour 4
X = data.drop(columns=["id", "label"]); y = data["label"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)
print(X_train.shape, X_test.shape)
```

> Full runnable version: [`../../hour5_machine_learning.ipynb`](../../hour5_machine_learning.ipynb)
