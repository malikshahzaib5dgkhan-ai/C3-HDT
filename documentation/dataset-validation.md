# Dataset Validation Status

No dataset CSVs are present locally, so file-level validation, fingerprints, and
the notebook's reported Cleveland/Statlog overlap could not be reproduced.

The notebook expects:

- `z_alizadeh_sani.csv` — no UCI record ID is recorded in the notebook.
- `cleveland.csv` — UCI Heart Disease, dataset 45.
- `statlog.csv` — UCI Statlog Heart, dataset 145.

Official UCI sources and acquisition notes are in [../data/README.md](../data/README.md).
The notebook reports 270 overlapping Cleveland/Statlog feature rows; treat that
as an unverified notebook statement until independently checked against the
licensed input files. No patient-level data is included in this repository.