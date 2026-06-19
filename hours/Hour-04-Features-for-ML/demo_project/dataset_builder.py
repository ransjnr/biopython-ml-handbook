#!/usr/bin/env python3
"""Hour 4 demo project: build a model-ready dataset from labelled FASTA files."""
import pandas as pd
from bioml.datasets import build_dataframe


def make_dataset(file_label_pairs, k=3, seed=42, out=None):
    frames = [build_dataframe(p, lab, k=k) for p, lab in file_label_pairs]
    data = pd.concat(frames, ignore_index=True)
    feats = [c for c in data.columns if c != "id"]
    data = data.drop_duplicates(subset=feats).sample(frac=1, random_state=seed)
    data = data.reset_index(drop=True)
    print("rows:", len(data), "| classes:", data["label"].value_counts().to_dict())
    if out:
        data.to_csv(out, index=False)
        print("saved ->", out)
    return data


if __name__ == "__main__":
    make_dataset([("data/sample/promoters.fasta", 1),
                  ("data/sample/non_promoters.fasta", 0)],
                 out="data/processed/promoter_kmers.csv")
