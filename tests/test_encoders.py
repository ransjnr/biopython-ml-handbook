"""Sanity tests for bioml.encoders. Run with: pytest -q"""
import numpy as np
from bioml.encoders import one_hot, one_hot_batch, kmer_vector, all_kmers, ordinal_encode


def test_one_hot_shape_and_values():
    m = one_hot("ACGT")
    assert m.shape == (4, 4)
    assert np.array_equal(m, np.eye(4))


def test_one_hot_batch_padding():
    batch = one_hot_batch(["AC", "ACGT"], length=4)
    assert batch.shape == (2, 4, 4)


def test_kmer_vector_length():
    assert len(kmer_vector("ACGTACGT", k=3)) == 4 ** 3
    assert len(all_kmers(2)) == 16


def test_ordinal():
    assert list(ordinal_encode("ACGT")) == [1, 2, 3, 4]
