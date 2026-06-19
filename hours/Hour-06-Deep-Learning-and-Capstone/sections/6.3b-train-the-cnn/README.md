# 6.3b Train & Evaluate the CNN

**Goal:** Fit the model and read the curves.

Watch train vs validation accuracy — if they diverge, you are overfitting (add Dropout / more data).

```python
from bioml.viz import plot_training_history
history = model.fit(X_tr, y_tr, validation_split=0.2,
                    epochs=20, batch_size=32, verbose=0)
loss, acc, auc = model.evaluate(X_te, y_te, verbose=0)
print(f"Test accuracy: {acc:.3f} | Test AUC: {auc:.3f}")
plot_training_history(history)
```

> Full runnable version: [`../../hour6_deep_learning.ipynb`](../../hour6_deep_learning.ipynb)
