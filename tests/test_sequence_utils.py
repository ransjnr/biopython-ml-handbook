"""Sanity tests for bioml.sequence_utils. Run with: pytest -q"""
from bioml.sequence_utils import (gc_content, validate_dna, reverse_complement,
                                  transcribe, translate)


def test_gc_content():
    assert gc_content("GGCC") == 100.0
    assert gc_content("ATAT") == 0.0
    assert abs(gc_content("ATGC") - 50.0) < 1e-6


def test_validate_dna():
    assert validate_dna("ACGTacgt")
    assert not validate_dna("ACGTN")


def test_reverse_complement():
    assert reverse_complement("GATTACA") == "TGTAATC"


def test_central_dogma():
    assert transcribe("ATGC") == "AUGC"
    assert translate("ATGTTTTAA") == "MF*"
