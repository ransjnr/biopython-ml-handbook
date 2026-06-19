# Capstone C — Variant Effect Mini-Predictor

**Level:** Advanced

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/projects/capstone_c_variant_effect/capstone_c.ipynb)

**Goal:** predict whether a single-base change is benign (0) or damaging (1).

**Pipeline:** `data/sample/variants.csv` (ref, alt, 21-bp context, label) → one-hot the context window + encode ref/alt → train a classifier → evaluate carefully with attention to **class imbalance and leakage**.

**Why it's hard:** realistic, high-stakes, and the data is deliberately noisy.
