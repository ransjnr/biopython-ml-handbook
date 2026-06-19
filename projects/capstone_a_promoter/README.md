# Capstone A — DNA Promoter Classifier

**Level:** Recommended

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/projects/capstone_a_promoter/capstone_a.ipynb)

**Goal:** predict whether a DNA sequence is a promoter (a gene's on-switch).

**Pipeline:** sample promoter/non-promoter FASTA → k-mer features (Random Forest) and one-hot (CNN) → train both → compare with ROC-AUC and confusion matrices → report the top motifs.

**Deliverable:** a notebook + `pipeline.py` and a short write-up of which k-mers were most predictive.
