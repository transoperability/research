# Universal Cyclic Non-Resolvability for All $q \ge 3$ and Complete Order-$25$ Classification of $1/5$-ACFU Group-Difference Arrays

- Author: Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326)
- Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)
- Follow-up to Concept DOI: https://doi.org/10.5281/zenodo.24864452 (v1.0.1: https://doi.org/10.5281/zenodo.24985507)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript proving universal cyclic non-resolvability of $\mathbb{Z}/q^2\mathbb{Z}$ for all $q \ge 3$, parabolic $pK_p$-resolvability for odd primes $p$, and the complete order-$25$ classification.
- `verification/verify.py`: Pure-integer AST 7-Zero verification suite.
- `witnesses/order25_acfu_summary.json`: Exact block and partition counts.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay Verification
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421517
