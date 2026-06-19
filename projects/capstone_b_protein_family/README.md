# Capstone B — Protein Family Classifier

**Level:** Intermediate

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/projects/capstone_b_protein_family/capstone_b.ipynb)

**Goal:** assign proteins to their family from sequence alone (multi-class).

**Pipeline:** `data/sample/protein_families.fasta` → amino-acid composition features → train a multi-class classifier → per-class report + confusion matrix.

**Stretch:** replace composition features with pre-trained **ESM** embeddings and measure the gain from transfer learning (see RESOURCES.md).
