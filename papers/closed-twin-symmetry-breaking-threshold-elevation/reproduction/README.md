# Closed-Twin Symmetry Breaking and Threshold Elevation in Seven-Vertex Combinatorial Threshold-Linear Networks

Version `1.0.0-rc1` (extends `v1.0.2`, doi:10.5281/zenodo.24978814, under Concept DOI `10.5281/zenodo.24705805`).

## Contents

- `paper/main.tex` and `paper/main.pdf`: Manuscript proving the universal open- vs. closed-twin dichotomy (Theorem 1), isospectral symmetry breaking between $M_1$ and $M_2$ at $k=0$ (Theorem 2), and the bounded-$t$ stability island on $M_3^{\mathrm{closed}}(1)$ (Theorem 3).
- `evidence/verify.py`: Standalone pure-stdlib Python 3 exact rational verifier (using only `fractions.Fraction` and exact integer arithmetic).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
```

Expected output:

```
CTLN_CLOSED_TWIN_PASS pos_controls=3 neg_controls=3 q_26=126000/100001 q_274=127400/100001 failures=0
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25301299
