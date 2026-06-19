#!/usr/bin/env python3
"""Hour 5 demo project: end-to-end promoter classifier."""
import pandas as pd
from bioml.datasets import make_dataset
from bioml.models import split, train_random_forest, evaluate_classifier


def main():
    data = make_dataset([("data/sample/promoters.fasta", 1),
                         ("data/sample/non_promoters.fasta", 0)], k=3)
    X = data.drop(columns=["id", "label"]); y = data["label"]
    X_tr, X_te, y_tr, y_te = split(X, y)
    model = train_random_forest(X_tr, y_tr)
    evaluate_classifier(model, X_te, y_te)

    importances = pd.Series(model.feature_importances_, index=X.columns)
    print("\nTop 10 k-mers (candidate motifs):")
    print(importances.sort_values(ascending=False).head(10))


if __name__ == "__main__":
    main()
