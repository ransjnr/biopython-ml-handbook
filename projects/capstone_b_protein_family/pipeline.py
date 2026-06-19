#!/usr/bin/env python3
"""Capstone B: protein family classifier (amino-acid composition + RF)."""
from collections import Counter
import pandas as pd
from Bio import SeqIO
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

AA = "ACDEFGHIKLMNPQRSTVWY"


def aa_composition(seq):
    seq = str(seq).upper(); n = len(seq) or 1
    c = Counter(seq)
    return [c.get(a, 0) / n for a in AA]


def main(path="data/sample/protein_families.fasta"):
    rows, labels = [], []
    for rec in SeqIO.parse(path, "fasta"):
        rows.append(aa_composition(rec.seq))
        labels.append(rec.description.split("family=")[-1])
    X = pd.DataFrame(rows, columns=list(AA)); y = pd.Series(labels)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25,
                                              stratify=y, random_state=42)
    clf = RandomForestClassifier(n_estimators=300, random_state=42).fit(X_tr, y_tr)
    pred = clf.predict(X_te)
    print(classification_report(y_te, pred))
    print("labels:", sorted(y.unique()))
    print(confusion_matrix(y_te, pred))


if __name__ == "__main__":
    main()
