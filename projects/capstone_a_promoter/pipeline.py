#!/usr/bin/env python3
"""Capstone A: promoter classifier (Random Forest, optional CNN)."""
import argparse, pandas as pd
from bioml.datasets import make_dataset
from bioml.models import split, train_random_forest, evaluate_classifier

PAIRS = [("data/sample/promoters.fasta", 1),
         ("data/sample/non_promoters.fasta", 0)]


def run_rf():
    data = make_dataset(PAIRS, k=3)
    X = data.drop(columns=["id", "label"]); y = data["label"]
    X_tr, X_te, y_tr, y_te = split(X, y)
    model = train_random_forest(X_tr, y_tr)
    evaluate_classifier(model, X_te, y_te)
    print(pd.Series(model.feature_importances_, index=X.columns).nlargest(10))


def run_cnn():
    import numpy as np
    from Bio import SeqIO
    from sklearn.model_selection import train_test_split
    from bioml.encoders import one_hot_batch
    from bioml.models import build_cnn
    seqs, y = [], []
    for path, lab in PAIRS:
        for rec in SeqIO.parse(path, "fasta"):
            seqs.append(str(rec.seq)); y.append(lab)
    L = max(len(s) for s in seqs)
    X = one_hot_batch(seqs, L); y = np.array(y)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2,
                                              stratify=y, random_state=42)
    m = build_cnn(L)
    m.fit(X_tr, y_tr, validation_split=0.2, epochs=20, batch_size=32, verbose=2)
    print("test:", m.evaluate(X_te, y_te, verbose=0))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cnn", action="store_true", help="use the CNN instead of RF")
    if ap.parse_args().cnn:
        run_cnn()
    else:
        run_rf()
