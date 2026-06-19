"""Hour 1 — solutions."""
from Bio.Seq import Seq

# 1
s = Seq("AATTCCGGAATT")
print(len(s), s.complement(), s.reverse_complement())

# 2
def gc_at(seq):
    seq = str(seq).upper()
    gc = 100 * (seq.count("G") + seq.count("C")) / len(seq)
    return gc, 100 - gc
print(gc_at("ATGGCCGC"))

# 3
def is_dna(seq):
    return set(str(seq).upper()) <= set("ACGT")
print(is_dna("ACGTACGT"), is_dna("ACGTXN"))

# 4
print(Seq("GATTACA").reverse_complement())   # TGTAATC
