# Data and Provenance

No raw clinical datasets are included. The primary notebook expects these local
filenames: `z_alizadeh_sani.csv`, `cleveland.csv`, and `statlog.csv`. Keep raw
downloads outside Git and verify each dataset's access and redistribution terms.

## Official Sources

- Cleveland Heart Disease: UCI Machine Learning Repository, dataset 45, <https://archive.ics.uci.edu/dataset/45/heart+disease>.
- Statlog Heart: UCI Machine Learning Repository, dataset 145, <https://archive.ics.uci.edu/dataset/145/statlog+heart>.
- Z-Alizadeh Sani: search the official UCI repository at <https://archive.ics.uci.edu/datasets?search=Z-Alizadeh%20Sani>. The notebook does not record a UCI dataset ID for this CSV.

Download from the official record, retain its citation and license, and place a
private local copy at the filename expected by the notebook. Record version,
retrieval date, file size, and SHA-256 in a reviewed data manifest. Do not add
patient-level clinical data or derived identifiers to this directory.

The notebook reports 270 exact feature-row matches between Cleveland and
Statlog. The source files are absent, so this overlap statement has not been
independently reproduced here. No verified local feature dictionary, dataset
fingerprint manifest, or overlap-report artifact was found.