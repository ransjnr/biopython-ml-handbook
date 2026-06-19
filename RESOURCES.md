# Resources

A curated list of everything referenced in the course: tools, databases,
datasets, documentation and further reading. Grouped by category.

## Core tools & environments
- **Google Colab** — free cloud notebooks (our environment): https://colab.research.google.com
- **Biopython** — the primary library: https://biopython.org
- **Biopython Tutorial & Cookbook** — official guide: https://biopython.org/DOCS/Tutorial/
- **scikit-learn** — classical ML: https://scikit-learn.org
- **TensorFlow / Keras** — deep learning (Hour 6): https://www.tensorflow.org

## Recommended bioinformatics tools
- **Galaxy** — no-code web pipelines: https://usegalaxy.org
- **Jalview** — multiple sequence alignment viewer: https://www.jalview.org
- **EMBOSS** — classic CLI analyses: https://emboss.sourceforge.net
- **NCBI BLAST** — similarity search: https://blast.ncbi.nlm.nih.gov

## Databases (where biological data lives)
- **NCBI** — sequences, genes, genomes: https://www.ncbi.nlm.nih.gov
- **NCBI Entrez (programmatic)**: https://www.ncbi.nlm.nih.gov/books/NBK25501/
- **Ensembl** — genomes & annotation: https://www.ensembl.org
- **UniProt** — protein sequences & function: https://www.uniprot.org
- **UCSC Genome Browser**: https://genome.ucsc.edu
- **PDB** — 3D protein structures: https://www.rcsb.org

## Datasets used / suggested in the course
- **Sample data (included in this repo)** — `data/sample/` (synthetic, runs offline).
- **E. coli promoter dataset (UCI)**:
  https://archive.ics.uci.edu/dataset/67/molecular+biology+promoter+gene+sequences
- **Splice-junction gene sequences (UCI)**:
  https://archive.ics.uci.edu/dataset/69/molecular+biology+splice+junction+gene+sequences
- **UniProt protein families** — query/download per family: https://www.uniprot.org
- **Kaggle biology datasets**: https://www.kaggle.com/datasets?tags=13208-Biology

## Deep learning for biology (further reading)
- **AlphaFold** (DeepMind): https://deepmind.google/science/alphafold/
- **ESM protein language models** (Meta AI): https://github.com/facebookresearch/esm
- **Nucleotide Transformer**: https://github.com/instadeepai/nucleotide-transformer

## Practice & learning
- **Rosalind** — bioinformatics coding problems: https://rosalind.info
- **Biostars** — community Q&A: https://www.biostars.org

> Tip: in notebooks you can fetch data straight from NCBI with `Bio.Entrez`
> (see Hour 3). Always set `Entrez.email` first.
