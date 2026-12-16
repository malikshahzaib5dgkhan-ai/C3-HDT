# FYP-I Progress

## Verified in the local checkout

- The primary tabular research notebook is valid Jupyter JSON and remains at the repository root.
- Baseline preprocessing, clinical metrics, and checkpoint-manager code are embedded in the notebook and now exist as standalone modules under `baseline/`.
- The two private inventory tables containing `patient_id` output in the separate ImageCAS notebook were removed; the code cells were preserved.
- No raw UCI input datasets are present locally.

## Incomplete or unverified

- No standalone Stability-Aware V1/V2 or feature-scoring implementation was found.
- Several notebook cells reference baseline modules that were not present in the original checkout; extracted files cover the embedded preprocessing, metrics, and checkpoint manager only.
- No environment lock, verified experiment manifest, or independently reproduced aggregate result table is present.
- The notebook's reported Cleveland/Statlog overlap has not been independently checked against local data.
- The designated base-paper reference is not explicit in the local research artifacts.

## Next actions

Recover the missing artifacts from the original research storage, validate data permissions, record provenance, and reproduce results before treating notebook outputs as final evidence.