# Frobenius Multiplier Preservation and Affine Collapse of Cyclic Length-21 Distance-10 Binary Codes

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Release:** `v1.0.0` (Assumption-change follow-up `SELF-25070729-H2` to Concept DOI `10.5281/zenodo.25070729`, Preceding public release `10.5281/zenodo.25173487`)
- **License:** CC-BY-4.0

## Contents
- `paper/main.tex`, `paper/main.pdf`, `SELF-25070729-H2_v1.0.0.pdf`: 3-page US Letter manuscript.
- `evidence/verify.py`: Standalone pure-integer Python 3 verifier (AST `(0,0,0,0,0,0,0)`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducibility
```bash
sha256sum -c SHA256SUMS
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25448417
