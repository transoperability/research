# Universal Four-Point Impossibility and Discriminant-Free Global Admissibility for All Even Central Moments Under Fixed MAD and Variance

Version: 1.0.1
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)
Date: 20 December 2026

## Contents

- `paper.tex` — LaTeX source for the 2-page A4 manuscript.
- `fig1_all_even_moments.pdf` — Vector PDF for Figure 1 (normalized opposite-side profiles across orders $2k \in \{4,6,8,10\}$).
- `verify_mmv_all_even_moments.py` — Pure rational verifier using only Python standard library modules (`fractions.Fraction` and `sys`); zero floating-point operations and zero assertions.
- `raw/make_fig1.py` — Figure generation script included for provenance (uses `matplotlib`; not required for verification).
- `RUN_RECORD.txt` — Exact verification output and environment metadata.
- `CHANGELOG.md` — Release history.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 digests for all packaged files.

## Verification

```bash
python3 verify_mmv_all_even_moments.py
python3 -O verify_mmv_all_even_moments.py
python3 verify_mmv_all_even_moments.py --negative
```

Expected exit codes: `0` (normal), `0` (`-O`, byte-identical stdout), `2` (`--negative`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25445442
