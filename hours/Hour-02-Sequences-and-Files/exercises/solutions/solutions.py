"""Hour 2 — solutions."""
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio import SeqIO

# 1
print(Seq("ATGTTTAAATAG").translate())     # MFK*

# 2
rec = SeqRecord(Seq("ATGAAATTTGGG"), id="my_gene.1", description="example")
SeqIO.write([rec], "my_gene.fasta", "fasta")
print("wrote my_gene.fasta")

# 3  -> see demo_project/fasta_toolkit.py (already prints longest/shortest)

# 4  -> after Hour 3 fetch:
# SeqIO.convert("NC_005816.gb", "genbank", "NC_005816.fasta", "fasta")
