# 6.3 Building a CNN in Colab

**Goal:** Define and train a Keras CNN.

Switch the runtime to **GPU** (Runtime → Change runtime type → GPU). We one-hot encode the sample sequences and train a small CNN.

```python
import numpy as np, pandas as pd
from Bio import SeqIO
from bioml.encoders import one_hot_batch
from bioml.models import build_cnn
from sklearn.model_selection import train_test_split

# Load sample sequences + labels
seqs, labels = [], []
for path, lab in [("data/sample/promoters.fasta", 1),
                  ("data/sample/non_promoters.fasta", 0)]:
    for rec in SeqIO.parse(path, "fasta"):
        seqs.append(str(rec.seq)); labels.append(lab)

L = max(len(s) for s in seqs)
X = one_hot_batch(seqs, length=L)
y = np.array(labels)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2,
                                          stratify=y, random_state=42)

model = build_cnn(seq_len=L)
model.summary()
```

> Full runnable version: [`../../hour6_deep_learning.ipynb`](../../hour6_deep_learning.ipynb)
