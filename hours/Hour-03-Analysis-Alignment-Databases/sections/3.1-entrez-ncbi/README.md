# 3.1 Talking to NCBI with Entrez

**Goal:** Fetch a real record from NCBI.

⚠️ Needs internet. Always set `Entrez.email`. Add `time.sleep(0.4)` in loops to respect NCBI's rate limit.

```python
from Bio import Entrez, SeqIO
Entrez.email = "you@example.com"   # <-- put YOUR email

handle = Entrez.efetch(db="nucleotide", id="NC_005816",
                       rettype="gb", retmode="text")
record = SeqIO.read(handle, "genbank"); handle.close()
print(record.id, "|", record.description)
print("length:", len(record), "| features:", len(record.features))
```

> Full runnable version: [`../../hour3_analysis_alignment.ipynb`](../../hour3_analysis_alignment.ipynb)
