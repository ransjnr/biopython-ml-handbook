# Data

## `sample/` — included, ready to use
Small **synthetic** datasets so every notebook runs **offline**, with no downloads:

| File | What it is | Used in |
|------|------------|---------|
| `example.fasta` | Two tiny sequences | Hour 2 |
| `promoters.fasta` | 120 sequences with planted promoter motifs (label 1) | Hours 4-5, Capstone A |
| `non_promoters.fasta` | 120 random sequences (label 0) | Hours 4-5, Capstone A |
| `protein_families.fasta` | Toy proteins from 3 families | Capstone B |
| `variants.csv` | Toy single-base variants + context | Capstone C |

The synthetic sequence files can be regenerated at any time:
```python
from bioml.datasets import write_sample_fastas
write_sample_fastas("data/sample")
```

## `raw/` — you download real datasets here
Larger, real-world datasets are **not** committed (see `.gitignore`). Download them
with the helper script, or follow the URLs in [`RESOURCES.md`](../RESOURCES.md):
```bash
python scripts/download_data.py --dataset promoters
```

## `processed/` — generated outputs
Cleaned, model-ready CSVs produced by the notebooks land here.

## Licences
Synthetic sample data is released under this repo's MIT licence. Real datasets keep
the licence of their source — check the dataset page before redistributing.
