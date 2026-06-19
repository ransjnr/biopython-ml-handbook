"""Encoders that turn sequences into numbers for machine learning (Hour 4)."""
from __future__ import annotations
from itertools import product
from collections import Counter
import numpy as np

BASES = "ACGT"
_BASE_INDEX = {b: i for i, b in enumerate(BASES)}


def one_hot(seq) -> np.ndarray:
    """One-hot encode a DNA sequence -> array of shape (len(seq), 4)."""
    s = str(seq).upper()
    m = np.zeros((len(s), 4), dtype=np.float32)
    for i, base in enumerate(s):
        j = _BASE_INDEX.get(base)
        if j is not None:
            m[i, j] = 1.0
    return m


def one_hot_batch(seqs, length: int) -> np.ndarray:
    """One-hot encode many sequences, padding/truncating to `length`.

    Returns an array of shape (n_sequences, length, 4) ready for a Keras CNN.
    """
    batch = np.zeros((len(seqs), length, 4), dtype=np.float32)
    for k, seq in enumerate(seqs):
        s = str(seq).upper()[:length]
        for i, base in enumerate(s):
            j = _BASE_INDEX.get(base)
            if j is not None:
                batch[k, i, j] = 1.0
    return batch


def all_kmers(k: int = 3):
    """Return the sorted list of all 4**k possible DNA k-mers (the vocabulary)."""
    return ["".join(p) for p in product(BASES, repeat=k)]


def kmer_vector(seq, k: int = 3, normalise: bool = False):
    """Count overlapping k-mers -> fixed-length vector of length 4**k."""
    s = str(seq).upper()
    vocab = all_kmers(k)
    counts = Counter(s[i:i + k] for i in range(len(s) - k + 1))
    vec = np.array([counts.get(km, 0) for km in vocab], dtype=np.float32)
    if normalise and vec.sum() > 0:
        vec = vec / vec.sum()
    return vec


def ordinal_encode(seq):
    """Map A,C,G,T -> 1,2,3,4 (unknown -> 0). Use with care: implies an order."""
    table = {"A": 1, "C": 2, "G": 3, "T": 4}
    return np.array([table.get(b, 0) for b in str(seq).upper()], dtype=np.int8)
