"""Dataset building + synthetic data generation (Hours 4-6)."""
from __future__ import annotations
import random
import numpy as np
import pandas as pd
from Bio import SeqIO
from .encoders import kmer_vector, all_kmers


def load_fasta(path):
    """Return a list of SeqRecord objects from a FASTA file."""
    return list(SeqIO.parse(path, "fasta"))


def build_dataframe(fasta_path, label, k: int = 3) -> pd.DataFrame:
    """Build a DataFrame of k-mer features (+ id, label) from one FASTA file."""
    vocab = all_kmers(k)
    rows = []
    for rec in SeqIO.parse(fasta_path, "fasta"):
        rows.append([rec.id] + list(kmer_vector(rec.seq, k=k)) + [label])
    cols = ["id"] + [f"kmer_{km}" for km in vocab] + ["label"]
    return pd.DataFrame(rows, columns=cols)


def make_dataset(file_label_pairs, k: int = 3, seed: int = 42) -> pd.DataFrame:
    """Combine labelled FASTA files into one clean, shuffled, de-duplicated table.

    file_label_pairs: list of (fasta_path, label).
    """
    frames = [build_dataframe(p, lab, k=k) for p, lab in file_label_pairs]
    data = pd.concat(frames, ignore_index=True)
    feature_cols = [c for c in data.columns if c not in ("id",)]
    data = data.drop_duplicates(subset=feature_cols)
    data = data.sample(frac=1, random_state=seed).reset_index(drop=True)
    print(f"Built dataset: {data.shape[0]} rows, {data.shape[1] - 2} features, "
          f"classes={data['label'].value_counts().to_dict()}")
    return data


# ---- synthetic data so every notebook runs offline -----------------------
def generate_synthetic_sequences(n=120, length=60, motifs=None, seed=0):
    """Generate random DNA sequences, optionally planting motifs (for positives)."""
    rng = random.Random(seed)
    seqs = []
    for _ in range(n):
        s = [rng.choice("ACGT") for _ in range(length)]
        if motifs:
            for motif in motifs:
                pos = rng.randint(0, length - len(motif))
                s[pos:pos + len(motif)] = list(motif)
        seqs.append("".join(s))
    return seqs


def write_sample_fastas(out_dir="data/sample", n=120, length=60, seed=0):
    """Write promoter / non-promoter sample FASTA files used in Hours 4-5."""
    import os
    os.makedirs(out_dir, exist_ok=True)
    pos = generate_synthetic_sequences(n, length, motifs=["TATAAT", "TTGACA"], seed=seed)
    neg = generate_synthetic_sequences(n, length, motifs=None, seed=seed + 1)
    for name, seqs in [("promoters.fasta", pos), ("non_promoters.fasta", neg)]:
        with open(os.path.join(out_dir, name), "w") as f:
            for i, s in enumerate(seqs):
                f.write(f">{name.split('.')[0]}_{i}\n{s}\n")
    print(f"Wrote sample FASTA files to {out_dir}/")
