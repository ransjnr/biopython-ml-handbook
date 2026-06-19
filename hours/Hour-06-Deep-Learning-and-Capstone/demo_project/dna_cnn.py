#!/usr/bin/env python3
"""Hour 6 demo project: a 1D-CNN that classifies DNA sequences."""
import numpy as np
from Bio import SeqIO
from sklearn.model_selection import train_test_split
from bioml.encoders import one_hot_batch
from bioml.models import build_cnn


def load(paths_labels):
    seqs, labels = [], []
    for path, lab in paths_labels:
        for rec in SeqIO.parse(path, "fasta"):
            seqs.append(str(rec.seq)); labels.append(lab)
    return seqs, np.array(labels)


def main():
    seqs, y = load([("data/sample/promoters.fasta", 1),
                    ("data/sample/non_promoters.fasta", 0)])
    L = max(len(s) for s in seqs)
    X = one_hot_batch(seqs, length=L)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2,
                                              stratify=y, random_state=42)
    model = build_cnn(seq_len=L)
    model.fit(X_tr, y_tr, validation_split=0.2, epochs=20, batch_size=32, verbose=2)
    loss, acc, auc = model.evaluate(X_te, y_te, verbose=0)
    print(f"Test accuracy: {acc:.3f} | Test AUC: {auc:.3f}")


if __name__ == "__main__":
    main()
