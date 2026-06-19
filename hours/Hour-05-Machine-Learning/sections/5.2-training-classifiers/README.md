# 5.2 Training Your First Classifiers

**Goal:** Swap algorithms with one interface.

Start simple (Logistic Regression), then a Random Forest — *a voting committee of decision trees*. Baseline before brilliance.

```python
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

logreg = LogisticRegression(max_iter=1000).fit(X_train, y_train)
print("LogReg       :", round(logreg.score(X_test, y_test), 3))

rf = RandomForestClassifier(n_estimators=300, random_state=42).fit(X_train, y_train)
print("RandomForest :", round(rf.score(X_test, y_test), 3))
```

> Full runnable version: [`../../hour5_machine_learning.ipynb`](../../hour5_machine_learning.ipynb)
