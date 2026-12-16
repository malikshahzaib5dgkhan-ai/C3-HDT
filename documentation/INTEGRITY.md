# Repository Integrity and Security Audit

## Audited

- The initial worktree was clean on `main`, tracking `origin/main`; no files were staged or committed during this work.
- All 28 initial root files were inventoried. SHA-256 comparison found no byte-identical duplicate files.
- `covered by isma.xlsx` and `work by Isma.xlsx` have different file hashes but identical normalized worksheet cell content. Both are retained pending owner approval.
- The primary research notebook is valid JSON. Two code cells contain syntax errors: one truncated reconciliation print statement and one malformed progress-file string. They are documented as broken and have not been changed because the missing source cannot be safely reconstructed.
- The two rendered patient-ID inventory tables were removed from the secondary ImageCAS notebook. All source cells were preserved, the aggregate completeness stream was retained, and the source-cell hash was unchanged.
- Targeted text and spreadsheet scans found no clear credential patterns in the research notebooks or workbook cell text. The initial inventory found an unrelated, tracked ZIP with an empty one-byte `credentials.json` entry and an OpenCage API-key placeholder. Password-like fields also occur in its phone-tracking code; no active credential value was confirmed, so treat any reused credentials as potentially exposed and rotate them.
- The ZIP is absent from the latest working-tree inventory; this agent did not delete it. Because it was tracked, it may remain in Git history. Ignoring or removing a working copy does not remove historical exposure; no history rewrite has been performed.
- No verified patient-level values were found in the primary notebook outputs. The secondary notebook's patient-ID tables were treated as sensitive and removed.

## Limitations

- The audit did not scan all Git history blobs for secrets, nor did it establish licensing/provenance for the JPEGs or every literature artifact.
- `rg`, `gitleaks`, `nbformat`, and third-party Python packages are not installed in the current environment. Static notebook checking used Python's JSON and AST parsers; notebook execution was not attempted.
- The local Python environment lacks the research dependencies, and the raw dataset CSVs are absent, so no model workflow was run.
- The small-format OOF values and notebook-reported metrics were not reproduced and are not represented as verified results.

## Pending Owner Review

No files have been deleted. See [deletion-candidates.md](deletion-candidates.md) for the exact proposed list. Do not publish the unrelated ZIP, unrelated OCT scans, or unattributed infographic without review.