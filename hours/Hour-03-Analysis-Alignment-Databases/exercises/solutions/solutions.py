"""Hour 3 — solutions (network items need internet)."""
from Bio import Entrez, SeqIO, Align, motifs
from Bio.Seq import Seq
Entrez.email = "you@example.com"

# 1
# h = Entrez.efetch(db="nucleotide", id="NC_005816", rettype="fasta", retmode="text")
# print(len(SeqIO.read(h, "fasta"))); h.close()

# 2
a = Align.PairwiseAligner(); a.mode = "global"
a.match_score, a.mismatch_score, a.gap_score = 2, -1, -3
print("score:", a.score("GATTACA", "GCATGCU"))

# 3
m = motifs.create([Seq("ATGCA"), Seq("ATGCC"), Seq("ATGCG"),
                   Seq("ATGCT"), Seq("ATGCA")])
print("consensus:", m.consensus)

# 4: sleeping keeps us under NCBI's ~3 requests/second limit, avoiding blocks.
