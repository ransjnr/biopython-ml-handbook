# 5.5 Demo: Promoter Classifier

**Goal:** Connect Hours 4-5 end to end.

Features → split → train → evaluate → inspect top k-mers (candidate motifs). ML should generate hypotheses, not just scores.

```python
import pandas as pd
from bioml.models import split, train_random_forest, evaluate_classifier

data = pd.read_csv("data/processed/promoter_kmers.csv")
X = data.drop(columns=["id", "label"]); y = data["label"]
X_tr, X_te, y_tr, y_te = split(X, y)
model = train_random_forest(X_tr, y_tr)
evaluate_classifier(model, X_te, y_te)

importances = pd.Series(model.feature_importances_, index=X.columns)
print("\nTop k-mers:\n", importances.sort_values(ascending=False).head(10))
```

> Full runnable version: [`../../hour5_machine_learning.ipynb`](../../hour5_machine_learning.ipynb)
