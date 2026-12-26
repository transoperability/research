# Exact Rational Left-Clipped Three-Point Optima and Cubic Dual Certificates for Mean–MAD–Variance Third-Moment Envelopes

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Sites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.0` (19 December 2026)

## Contents
- `SELF-24961794-H67_1.0.0.pdf` — 2-page A4 compiled manuscript
- `paper.tex` — LaTeX source
- `fig1_lc_dual.pdf` — Vector dual-slack & optimum-curve figure
- `verify_mmv_lc_dual.py` — Pure exact-rational (`fractions.Fraction`, `sys`) dual-mode verifier
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Companion metadata
- `SHA256SUMS` — SHA-256 checksums for all packaged entries

## Verification Summary
- Dual-mode run (`python3 verify_mmv_lc_dual.py` and `python3 -O verify_mmv_lc_dual.py`): `8/8 PASSED`, `DIFF_BYTES=0`
- Negative control (`--negative`): exit code `2`
- Left-clipped pocket (13 points from `doi:10.5281/zenodo.25417826`): `9/9` points with `v >= v_2pt^L = 2/25` certified with zero-gap rational primal-dual optimality; `4/4` points with `v < v_2pt^L` proved infeasible for left-endpoint pinning (`p_3 < 0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25419230
