# Global One-Parameter Dual Width Envelope and Mean-Free Cancellation Law for Bounded Third Central Moments

Version: 1.0.3 (24 December 2026)
Record DOI: 10.5281/zenodo.25552722 (previous version: 10.5281/zenodo.25424785)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326

## Contents
- `global-one-parameter-dual-width-envelope-1.0.3.pdf`: Standalone 2-page A4 manuscript PDF (byte-identical to the standalone release artifact).
- `paper.tex`: LaTeX source for the 2-page A4 manuscript.
- `fig1_width_envelope.pdf`: Vector 2-panel figure showing `W_kc(L,d,v)` (mean-free branch valid for `v >= (d/4) max(L,R)`) and numerical comparison with `2*B_rad(d,v)` across the 1,230-point grid.
- `verify_mmv_width_envelope.py`: Standalone exact rational verifier (`fractions.Fraction`, `math.isqrt`, `sys`; zero floats, zero asserts).
- `CHANGELOG.md`: Version history.
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Verification run summary.
- `SHA256SUMS`: SHA-256 digests of all packaged payload files.

## Reproduction
```bash
python3 -I -B verify_mmv_width_envelope.py
python3 -I -B -O verify_mmv_width_envelope.py
python3 -I -B verify_mmv_width_envelope.py --negative   # expected exit code 2
pdflatex -interaction=nonstopmode paper.tex
sha256sum -c SHA256SUMS
```
Expected verifier summary: `SUMMARY PASSED=12 FAILED=0`, `GRID_TOTAL=1230 DUAL_OK=1230/1230 WALL_ZERO_OK=30/30 FLOOR_ZERO_OK=30/30`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25552722

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25649042
