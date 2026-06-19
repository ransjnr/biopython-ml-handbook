# Hour 3 — Sequence Analysis, Alignment & Databases

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/hours/Hour-03-Analysis-Alignment-Databases/hour3_analysis_alignment.ipynb)

*Pull real data from NCBI, search for relatives, and align sequences.*

## Objectives
- Fetch sequences from NCBI using Bio.Entrez
- Run a BLAST search for similar sequences
- Align two sequences with PairwiseAligner
- Understand multiple sequence alignment and motifs
- Assemble a small fetch-and-analyse pipeline

## Sections
- **3.1 Talking to NCBI with Entrez** — Fetch a real record from NCBI.
- **3.2 Searching for Relatives with BLAST** — Find similar sequences in NCBI's database.
- **3.3 Pairwise Alignment** — Compare two sequences letter by letter (runs offline).
- **3.4 Multiple Alignment & Motifs** — Find conserved patterns (runs offline).
- **3.5 Demo: Fetch-and-Analyse Pipeline** — Chain fetch + analyse into one loop.

## What's in this folder
- **`hour3_analysis_alignment.ipynb`** — the full, runnable lesson (open in Colab).
- **`sections/`** — one subfolder per section with notes + focused source code.
- **`exercises/`** — practice questions; full solutions in `exercises/solutions/`.
- **`demo_project/`** — the guided build for this hour.
