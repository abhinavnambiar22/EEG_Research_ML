# EEG Classification Workflow

Notebook-first EEG classification project for distinguishing non-target vs target trials from Excel-based EEG recordings.

## Repository Layout

```text
.
├─ notebooks/
│  ├─ pipeline/
│  │  ├─ 01_preprocessing.ipynb
│  │  ├─ 02_feature_extraction.ipynb
│  │  ├─ 03_feature_selection.ipynb
│  │  └─ 04_training.ipynb
│  ├─ experiments/
│  └─ archive/
├─ data/
│  └─ reference/
├─ reports/
│  └─ results/
└─ scripts/
```

## Main Pipeline

Open the notebooks in this order:

1. [01_preprocessing.ipynb](notebooks/pipeline/01_preprocessing.ipynb)
   Reads raw EEG trial Excel files from `../EEG_Data/Excel/Raw`, filters signals, and writes FFT-domain files to `../EEG_Data/Excel/Preprocessed`.
2. [02_feature_extraction.ipynb](notebooks/pipeline/02_feature_extraction.ipynb)
   Converts preprocessed trials into tabular EEG features in the ignored `extracted/` folder.
3. [03_feature_selection.ipynb](notebooks/pipeline/03_feature_selection.ipynb)
   Splits data, scales features, runs feature selection, and writes selected datasets to the ignored `selected/` folder.
4. [04_training.ipynb](notebooks/pipeline/04_training.ipynb)
   Loads the selected features, visualizes the data, and trains classifiers.

## Data Assumptions

- Raw source data is expected outside this repo at `D:\Projects\EEG Research\EEG_Data`.
- Generated folders such as `extracted/`, `selected/`, `plots_results/`, and `models/` are ignored.
- Tracked files in `data/reference/` and `reports/results/` are lightweight reference artifacts kept for context.

## Supporting Material

- [Project Map](docs/PROJECT_MAP.md) explains how the notebooks relate to each other.
- `notebooks/experiments/` contains alternative modeling directions such as STFT, MEMD, and broader classifier experiments.
- `notebooks/archive/` contains older retained work that is useful for reference but is not the main execution path.
