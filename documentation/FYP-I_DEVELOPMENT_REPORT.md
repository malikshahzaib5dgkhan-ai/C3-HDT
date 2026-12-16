# FYP-I Development Report

## Scope

The local FYP-I artifact is `C3_HDT_Research_V2.ipynb`, a Google Colab-oriented notebook for conventional tabular CAD classifiers, feature selection, and nested evaluation. It contains a Modified SHOW implementation and repeated analysis sections. The separately retained ImageCAS notebook is a different study and is not included in FYP-I results.

## Repository Work

- Organized the original papers and presentation under `documentation/references/` and literature/tracking workbooks under `documentation/research_tracking/`.
- Extracted the notebook's embedded baseline preprocessing, metrics, and checkpoint-manager modules into `baseline/` without changing their algorithms.
- Corrected the checkpoint-manager source generator's invalid file mode so rerunning it does not recreate a syntax error.
- Added data, privacy, reproducibility, limitations, and FYP-II roadmap documentation.
- Removed two saved ImageCAS patient-ID inventory tables while leaving notebook code and the aggregate completeness output intact.

## Current Limits

The primary notebook's saved aggregates are not independently reproducible from this checkout. The three expected CSV inputs are absent, notebook package versions are configured rather than environment-verified, and some cells contain malformed or incomplete Python source. Standalone Stability-Aware V1/V2 and feature-scoring modules were not found. The intended base-paper artifact is not explicitly identified.

No model was retrained, and no experimental performance claim is made in this report.