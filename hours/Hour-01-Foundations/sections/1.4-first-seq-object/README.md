# 1.4 Your First Seq Object

**Goal:** Create and manipulate a biological sequence.

The **Seq** object behaves like a string but knows it is biology.

```python
from Bio.Seq import Seq

dna = Seq("ATGGCCATTGTAATGGGCCGC")
print(dna)                      # the sequence
print("length:", len(dna))      # 21
print("first codon:", dna[0:3]) # ATG
print("G count:", dna.count("G"))

# Biology-aware methods:
print("complement        :", dna.complement())
print("reverse complement:", dna.reverse_complement())
```

> Full runnable version: [`../../hour1_foundations.ipynb`](../../hour1_foundations.ipynb)
