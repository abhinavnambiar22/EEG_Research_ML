# Project Map

## Execution Flow

The intended notebook chain is:

1. [01_preprocessing.ipynb](../notebooks/pipeline/01_preprocessing.ipynb)
2. [02_feature_extraction.ipynb](../notebooks/pipeline/02_feature_extraction.ipynb)
3. [03_feature_selection.ipynb](../notebooks/pipeline/03_feature_selection.ipynb)
4. [04_training.ipynb](../notebooks/pipeline/04_training.ipynb)

## Stage Details

### 1. Preprocessing

[01_preprocessing.ipynb](../notebooks/pipeline/01_preprocessing.ipynb) reads raw EEG trial files, estimates sampling frequency from the `Time` column, applies filtering, and creates frequency-domain outputs under the external `EEG_Data/Excel/Preprocessed` location.

### 2. Feature Extraction

[02_feature_extraction.ipynb](../notebooks/pipeline/02_feature_extraction.ipynb) iterates through subjects and trial blocks, then computes channel-wise EEG band features. The repository contains two generated feature-table variants in the ignored `extracted/` folder:

- `energy_band_all.xlsx`
- `energy_band_all_spectral.xlsx`

The richer spectral table includes log-relative band powers plus spectral entropy and `sef95`.

### 3. Feature Selection

[03_feature_selection.ipynb](../notebooks/pipeline/03_feature_selection.ipynb) handles train/test split, scaling, and feature selection before saving selected matrices into the ignored `selected/` folder.

### 4. Training

[04_training.ipynb](../notebooks/pipeline/04_training.ipynb) loads the selected data, visualizes the feature space, performs undersampling, and trains classification models. The tracked summary metrics live in [model_results.csv](../reports/results/model_results.csv).

## Experiments vs Pipeline

The structured pipeline above is the clearest execution path. The notebooks in `notebooks/experiments/` are side branches:

- `eeg_classify.ipynb`: broader classifier and feature-selection experiments
- `final_model.ipynb`: older mixed workflow
- `memd.ipynb`: MEMD-based feature experiments
- `stft.ipynb`: STFT-based feature extraction and SVM pipeline
- `visualize_data.ipynb`: raw signal inspection
- `time_domain.ipynb`: small time-domain exploration

## Known Drift

The repo contains some notebook-to-artifact drift:

- the pipeline notebooks define the intended order
- some saved outputs in ignored folders reflect newer experiments than the last saved notebook outputs
- `selected/` currently reflects a richer spectral-feature run than the older executed output captured inside `03_feature_selection.ipynb`

Treat the pipeline notebooks as the main narrative, and the ignored output folders as generated artifacts that may need to be regenerated for a fully clean rerun.
