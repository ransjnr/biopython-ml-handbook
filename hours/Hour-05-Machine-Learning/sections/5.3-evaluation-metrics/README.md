# 5.3 Evaluation: Beyond Accuracy

**Goal:** Read the full picture, not just accuracy.

Precision = of those flagged positive, how many were right. Recall = of all positives, how many caught. F1 balances them. ROC-AUC is threshold-free.

```python
from sklearn.metrics import classification_report, roc_auc_score
from bioml.viz import plot_confusion_matrix, plot_roc
from sklearn.metrics import confusion_matrix

y_pred = rf.predict(X_test)
y_prob = rf.predict_proba(X_test)[:, 1]
print(classification_report(y_test, y_pred))
print("ROC-AUC:", round(roc_auc_score(y_test, y_prob), 3))
plot_confusion_matrix(confusion_matrix(y_test, y_pred)); plot_roc(y_test, y_prob)
```

> Full runnable version: [`../../hour5_machine_learning.ipynb`](../../hour5_machine_learning.ipynb)
