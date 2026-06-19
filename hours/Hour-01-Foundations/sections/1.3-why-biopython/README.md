# 1.3 Why Python and Biopython?

**Goal:** Install Biopython and confirm it works.

Biopython gives you clean objects and functions so you write *intent*, not plumbing (file formats, reverse complements, codon tables).

```python
# In Colab the SETUP cell already installed everything. If not:
# !pip install biopython
import Bio
print("Biopython version:", Bio.__version__)
```

> Full runnable version: [`../../hour1_foundations.ipynb`](../../hour1_foundations.ipynb)
