# Bounded-Support Mean-MAD-Variance Upside-Cubic Envelopes

Companion package for *Bounded-Support Mean-MAD-Variance Upside-Cubic Envelopes: Exact Quadratic Certificates, Support Clipping, and the 2x / 9/2x Unimodal Separation* (Version 1.0.3).

## Contents

- `Jung_2026_mmv-upside-cubic-envelopes-1.0.3.pdf`: Compiled A4 manuscript PDF (2 pages).
- `paper.tex`: LaTeX source.
- `verify_mmv_upside_cubic_envelopes.py`: Pure exact rational verifier (`fractions`, `math.isqrt`, `sys`; zero floats, zero assertions).
- `out_norm.txt`, `out_opt.txt`: Captured `-I -B` and `-O -I -B` verification outputs (`DIFF_BYTES=0`).
- `CITATION.cff`: Citation metadata.
- `CHANGELOG.md`: Version history.
- `RUN_RECORD.txt`: Verification run log and AST import record.
- `SHA256SUMS`: SHA-256 checksums for all packaged companion files.

## Reproduction

```bash
python3 -I -B verify_mmv_upside_cubic_envelopes.py
python3 -O -I -B verify_mmv_upside_cubic_envelopes.py
python3 -I -B verify_mmv_upside_cubic_envelopes.py --negative   # exits with status 1
sha256sum -c SHA256SUMS
```

Previous public version DOI: https://doi.org/10.5281/zenodo.25543535

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25543535

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648107
