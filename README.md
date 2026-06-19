# Biopython for Machine Learning and Bioinformatics

**A hands-on, six-hour course — from your first DNA sequence to deep-learning models.**
Companion code repository for the handbook by **Ransford Oppong**.

[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Made with Biopython](https://img.shields.io/badge/made%20with-Biopython-1FA56B.svg)]()

---

## What is this?

This repository contains **everything you need to complete the course**: runnable
Google Colab notebooks, an importable helper package (`bioml`), sample datasets so
every notebook runs offline, exercises with full solutions, three capstone projects,
and a curated list of resources.

The course is organised into **six one-hour blocks**. Work through them in order —
each hour builds on the last.

| Hour | Topic | Open in Colab |
|------|-------|---------------|
| 1 | Foundations: Biology Meets Code | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/hours/Hour-01-Foundations/hour1_foundations.ipynb) |
| 2 | Sequences, Files & the SeqRecord | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/hours/Hour-02-Sequences-and-Files/hour2_sequences_and_files.ipynb) |
| 3 | Sequence Analysis, Alignment & Databases | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/hours/Hour-03-Analysis-Alignment-Databases/hour3_analysis_alignment.ipynb) |
| 4 | From Biology to Data: Features for ML | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/hours/Hour-04-Features-for-ML/hour4_features_for_ml.ipynb) |
| 5 | Machine Learning for Bioinformatics | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/hours/Hour-05-Machine-Learning/hour5_machine_learning.ipynb) |
| 6 | Deep Learning & the Capstone | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ransjnr/biopython-ml-handbook/blob/main/hours/Hour-06-Deep-Learning-and-Capstone/hour6_deep_learning.ipynb) |

---

## Quick start (Google Colab — recommended)

1. Click any **Open in Colab** badge above.
2. Run the first **SETUP** cell. It clones this repo, installs dependencies, and
   you are ready to go. No local install required.

## Quick start (local)

```bash
git clone https://github.com/ransjnr/biopython-ml-handbook.git
cd biopython-ml-handbook
pip install -e .            # installs the bioml helper package + dependencies
jupyter lab                 # or: jupyter notebook
```

---

## Repository layout

```
biopython-ml-handbook/
├── README.md                 <- you are here
├── RESOURCES.md              <- every dataset / tool / docs URL used in the course
├── pyproject.toml            <- makes `bioml` installable with `pip install -e .`
├── requirements.txt
├── LICENSE
│
├── bioml/                    <- the importable helper package (course source code)
│   ├── sequence_utils.py     <- gc_content, summarise_fasta, sliding-window GC, ...
│   ├── encoders.py           <- one_hot, kmer_vector, ordinal_encode, ...
│   ├── datasets.py           <- build_dataframe, make_dataset, synthetic data
│   ├── models.py             <- train/evaluate helpers + the Keras CNN
│   └── viz.py                <- plotting helpers (confusion matrix, ROC, ...)
│
├── hours/                    <- the course, one folder per hour
│   ├── Hour-01-Foundations/
│   │   ├── README.md
│   │   ├── hour1_foundations.ipynb      <- the runnable notebook (the spine)
│   │   ├── sections/                    <- one folder per section (1.1 ... 1.5)
│   │   ├── exercises/                   <- practice.md + solutions/
│   │   └── demo_project/                <- the chapter's demo project
│   ├── Hour-02-Sequences-and-Files/
│   ├── ...
│   └── Hour-06-Deep-Learning-and-Capstone/
│
├── data/
│   ├── README.md             <- data sources, licences, download instructions
│   ├── sample/               <- small ready-to-use datasets (run everything offline)
│   ├── raw/                  <- (you download larger real datasets here)
│   └── processed/            <- generated, model-ready files land here
│
├── projects/                 <- the three capstone projects
│   ├── capstone_a_promoter/
│   ├── capstone_b_protein_family/
│   └── capstone_c_variant_effect/
│
├── scripts/                  <- helper scripts (e.g. download real datasets)
└── tests/                    <- quick sanity tests for the bioml package
```

---

## How to use this repo with the handbook

Each **Hour** folder maps to a **Chapter** in the handbook. Inside an hour you will find:

- a single **notebook** that contains the full, runnable lesson (best in Colab);
- a **`sections/`** folder with one subfolder per section topic, each holding a short
  README and the focused source code for that idea;
- an **`exercises/`** folder with the practice questions and a **`solutions/`** folder;
- a **`demo_project/`** folder with the chapter's guided build.

Read the handbook, open the matching notebook, and code along.

## License
MIT © 2025 Ransford Oppong. See [LICENSE](LICENSE).
