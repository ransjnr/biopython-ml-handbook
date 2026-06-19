# 2.2 SeqRecord: Giving a Sequence Identity

**Goal:** Bundle a sequence with metadata.

A **SeqRecord** = a Seq + id, name, description, features and annotations. Think of it as the sequence's *passport*.

```python
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

rec = SeqRecord(Seq("ATGGCCATTGTAATGGGCCGCTGA"),
                id="NC_DEMO.1", name="demo_gene",
                description="A small demonstration gene")
rec.annotations["organism"] = "Synthetica exampleii"
print(rec.id, "|", rec.description)
print("organism:", rec.annotations["organism"], "| length:", len(rec))
```

> Full runnable version: [`../../hour2_sequences_and_files.ipynb`](../../hour2_sequences_and_files.ipynb)
