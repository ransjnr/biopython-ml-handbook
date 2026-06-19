# 1.5 Demo: GC-Content Calculator

**Goal:** Build your first bioinformatics tool.

GC content = percentage of bases that are G or C. GC-rich regions are more stable and often mark genes.

```python
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

def gc_content(sequence):
    """Return GC content of a DNA sequence as a percentage."""
    s = str(sequence).upper()
    gc = s.count("G") + s.count("C")
    return 100 * gc / len(s)

dna = Seq("ATGGCCATTGTAATGGGCCGCTAAAGGC")
print(f"My function : {gc_content(dna):.1f}%")
print(f"Biopython   : {gc_fraction(dna) * 100:.1f}%")

# (Same function is available as bioml.gc_content)
from bioml import gc_content as bioml_gc
print("bioml       :", round(bioml_gc(dna), 1), "%")
```

> Full runnable version: [`../../hour1_foundations.ipynb`](../../hour1_foundations.ipynb)
