# SELF-25064290-H5 (Version 1.0.0)

**Path-Radius Feedback Isolation Bounds for Weighted Graphs with Star-Bush Components**

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Concept DOI**: `10.5281/zenodo.25064290`
- **Status**: `1.0.0` (`EXTERNAL_RELEASE: HOLD`)

## Contents
- `paper/main.tex`, `paper/main.pdf`: 2-page manuscript (Paper Style v1.7.1)
- `verification/verify.py`: Standalone pure-integer Python 3 verifier (28 checks, AST clean, dual-mode `DIFF=0`)
- `witnesses/witnesses.json`: Verified witness table (`6` instances)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`

## Reproducing Verification
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25625767
