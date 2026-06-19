#!/usr/bin/env python3
"""Capstone C: variant-effect mini-predictor."""
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score
from bioml.encoders import one_hot


def featurise(row):
    return np.concatenate([one_hot(row["context"]).flatten(),
                           one_hot(row["ref"]).flatten(),
                           one_hot(row["alt"]).flatten()])


def main(path="data/sample/variants.csv"):
    df = pd.read_csv(path)
    X = np.vstack(df.apply(featurise, axis=1)); y = df["label"].values
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25,
                                              stratify=y, random_state=42)
    clf = RandomForestClassifier(n_estimators=400, random_state=42).fit(X_tr, y_tr)
    pred = clf.predict(X_te); prob = clf.predict_proba(X_te)[:, 1]
    print(classification_report(y_te, pred))
    print("ROC-AUC:", round(roc_auc_score(y_te, prob), 3))


if __name__ == "__main__":
    main()
