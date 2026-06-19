"""bioml — helper package for the Biopython for ML and Bioinformatics course."""
from .sequence_utils import (
    gc_content, validate_dna, reverse_complement, transcribe, translate,
    summarise_fasta, sliding_window_gc,
)
from .encoders import one_hot, one_hot_batch, kmer_vector, all_kmers, ordinal_encode
from .datasets import (
    load_fasta, build_dataframe, make_dataset,
    generate_synthetic_sequences, write_sample_fastas,
)

__all__ = [
    "gc_content", "validate_dna", "reverse_complement", "transcribe", "translate",
    "summarise_fasta", "sliding_window_gc",
    "one_hot", "one_hot_batch", "kmer_vector", "all_kmers", "ordinal_encode",
    "load_fasta", "build_dataframe", "make_dataset",
    "generate_synthetic_sequences", "write_sample_fastas",
]
__version__ = "1.0.0"
