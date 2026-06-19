# 5.4 Cross-Validation & Tuning

**Goal:** Get trustworthy estimates and better settings.

Cross-validation rotates the test fold and averages. Report **mean ± std**. `GridSearchCV` searches hyperparameters.

```python
from sklearn.model_selection import cross_val_score, GridSearchCV
from sklearn.ensemble import RandomForestClassifier

scores = cross_val_score(rf, X, y, cv=5, scoring="f1")
print(f"F1: {scores.mean():.3f} +/- {scores.std():.3f}")

grid = GridSearchCV(RandomForestClassifier(random_state=42),
                    {"n_estimators": [100, 300], "max_depth": [None, 10, 20]},
                    cv=5, scoring="f1").fit(X_train, y_train)
print("best params:", grid.best_params_)
```

> Full runnable version: [`../../hour5_machine_learning.ipynb`](../../hour5_machine_learning.ipynb)
