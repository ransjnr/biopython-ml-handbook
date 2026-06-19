# 4.4 Data Hygiene: Avoiding Disasters

**Goal:** Spot and prevent data leakage.

⚠️ The classic trap: near-identical sequences in both train and test inflate scores. Fixes: de-duplicate, split by similarity, report precision/recall on imbalanced data, fit scalers on training data only.

> Full runnable version: [`../../hour4_features_for_ml.ipynb`](../../hour4_features_for_ml.ipynb)
