# Exact Dual Characterization of the Three-Point Skewness Ceiling on Bounded Four-Moment Domains

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Sites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.2` (22 December 2026)

## Contents
- `SELF-24961794-H88_v1.0.2.pdf` — Compiled manuscript (2 pp. A4)
- `paper.tex` — LaTeX source
- `fig1_skew_ceiling.pdf` — Vector dual-gap and feasible-domain figure
- `verify_skew_ceiling.py` — Pure exact-rational (`fractions.Fraction`, `math.isqrt`, `sys`) dual-mode verifier
- `raw/make_fig1.py` — Figure generation script
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Companion metadata
- `SHA256SUMS` — SHA-256 checksums for all other packaged entries

## Verification
- Dual-mode exact run: `python3 -I -B verify_skew_ceiling.py` and `python3 -O -I -B verify_skew_ceiling.py` (`ALL_CHECKS_PASSED=True`, byte-identical stdout)
- Negative control: `python3 -I -B verify_skew_ceiling.py --negative` (exit `1`, `NEGATIVE_CONTROL_CAUGHT=True`)

Previous public version DOI: https://doi.org/10.5281/zenodo.25509969

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25543499
