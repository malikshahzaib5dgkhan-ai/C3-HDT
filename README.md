# C³-HDT: Causal, Clinical and Computational Human Digital Twin for Coronary Artery Disease

## Research Overview

C³-HDT is a final-year research project exploring a pathway toward a human digital twin for coronary artery disease (CAD). The available FYP-I implementation is primarily a tabular machine-learning research notebook comparing conventional classifiers and feature-selection approaches. This repository does not yet contain a clinically validated digital twin.

## Problem Statement

CAD risk and treatment decisions depend on interacting clinical and anatomical factors, while small public datasets, inconsistent validation, and overlapping cohorts can produce misleading model performance. A reproducible research workflow is needed before more ambitious causal or patient-specific modeling can be evaluated.

## Research Objectives

- Establish a traceable baseline workflow for public tabular CAD datasets.
- Compare conventional classifiers and feature-selection methods using leakage-aware evaluation.
- Document data provenance, cohort overlap, experiment settings, and uncertainty.
- Define the next-stage requirements for causal and computational modeling without claiming those components are implemented.

## Proposed Methodology

The primary notebook documents ingestion of the Z-Alizadeh-Sani, Cleveland Heart Disease, and Statlog Heart datasets; preprocessing; feature selection; and classifier evaluation. It includes a Modified SHOW implementation and nested cross-validation workflows. Cleveland and Statlog are documented in the notebook as substantially overlapping; they must not be treated as independent cohorts without a verified deduplication protocol. Exact local inputs and some imported baseline modules remain unavailable, so the complete workflow is not currently reproducible from this checkout.

The separate ImageCAS notebook is retained under `documentation/secondary_study/`. It describes a proposed CT-imaging audit and segmentation workflow and is not evidence that imaging models or an integrated digital twin have been completed.

## Base Paper and References

The designated base paper could not be identified unambiguously from the local artifacts. The repository includes several related papers; see [documentation/references/README.md](documentation/references/README.md). Please confirm the intended base-paper citation before publication.

## Clinical Datasets

No raw datasets are included. Expected tabular filenames referenced by the notebook are `z_alizadeh_sani.csv`, `cleveland.csv`, and `statlog.csv`. See [data/README.md](data/README.md) for official sources and setup notes. Do not publish patient-level data, identifying records, or predictions without explicit authorization and a dataset license that permits redistribution.

## Repository Structure

```text
C3-HDT/
├── C3_HDT_Research_V2.ipynb
├── baseline/
├── proposed_model/
├── data/
├── results/
├── predictions/
├── checkpoints/
├── figures/
├── documentation/
├── logs/
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Use a Python environment compatible with the listed packages, then install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The requirements are intentionally unpinned: no verified environment lock or captured package-version record is present. The notebook's version dictionary records configured values, not verified installed versions.

## Reproduction

1. Obtain each dataset from its official source and confirm its terms of use.
2. Keep raw inputs in private storage; do not add them to Git.
3. Configure the notebook's data paths for the selected runtime. The current notebook contains Google Colab/Drive-specific paths and is not yet a portable local entry point.
4. Run the notebook from a clean environment and preserve sanitized configuration, aggregate metrics, and execution logs.
5. Record the dataset version, checksums, split strategy, random seed, package versions, and exact notebook revision for each run.

This procedure has not been validated end-to-end in the current checkout because the input CSVs and some historical artifacts are absent.

## FYP-I Implementation Status

The primary notebook contains conventional classifier workflows, preprocessing and evaluation logic, and Modified SHOW code. The baseline preprocessing, metrics, and checkpoint-manager modules are extracted from source strings embedded in that notebook. Standalone Stability-Aware V1/V2 and feature-scoring source files were not found locally. No verified run manifest or local input dataset is available. See [documentation/PROGRESS.md](documentation/PROGRESS.md).

### Verified Experimental Results

No experimental result is independently verified from the files currently available. The notebook contains saved tables and plots, but their inputs, complete run provenance, and some dependencies are missing. Those values are therefore not presented here as reproduced results.

## Research Limitations

- Public tabular datasets are small and may overlap; their results do not establish clinical utility or generalizability.
- Dataset availability, provenance, preprocessing choices, and execution environments are incomplete locally.
- The saved notebook outputs do not substitute for reproducible runs with documented inputs and splits.
- No prospective clinical validation, deployment study, or integrated patient-specific digital twin is available.
- The ImageCAS workflow is a separate proposal and has not been integrated with the FYP-I tabular study.

## FYP-II Roadmap

FYP-II may investigate a structural causal model (SCM), patient-specific coronary anatomy and hemodynamic simulation, and integration with clinical data. These are future objectives, not implemented capabilities. Work should begin with a reviewed protocol, licensed data access, leakage-safe cohort design, verification against domain experts, and an explicit clinical-validation plan. See [documentation/FYP-II_ROADMAP.md](documentation/FYP-II_ROADMAP.md).

## Data Privacy

This repository is for research and is not a medical device or clinical decision-support system. Do not commit unauthorized raw clinical data, patient identifiers, patient-level predictions, credentials, or restricted model checkpoints. Keep approved public aggregate results separate from private working data and follow the source dataset's license and institutional requirements.