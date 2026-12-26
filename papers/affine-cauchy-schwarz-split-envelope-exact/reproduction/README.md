# Affine Cauchy-Schwarz Split Envelope, Exact Boundary Sharpness, and Universal Improvement Over Kink-Contact Bounds

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.3 (23 December 2026)
Record DOI: 10.5281/zenodo.25552753 (previous version: 10.5281/zenodo.25427571)

## Contents
- `affine-cauchy-schwarz-split-envelope-exact-1.0.3.pdf` — Standalone 2-page A4 manuscript PDF (byte-identical to the release artifact)
- `paper.tex` — LaTeX source for the 2-page A4 manuscript
- `fig1_cs_affine.pdf` — Two-panel vector figure (asymmetric slice and peak width reduction by mean)
- `verify_mmv_cs_affine.py` — Standalone exact rational verifier (fractions.Fraction, math.isqrt, sys; zero floats, zero asserts)
- `CHANGELOG.md` — Release history
- `CITATION.cff` — Citation metadata
- `RUN_RECORD.txt` — Verifier execution summary
- `SHA256SUMS` — SHA-256 checksums for all packaged payload files

## Reproducing the Exact Verification
```bash
python3 -I -B verify_mmv_cs_affine.py
python3 -I -B -O verify_mmv_cs_affine.py
python3 -I -B verify_mmv_cs_affine.py --negative
```
Expected exit codes: `0` (normal, `PASSED=15 FAILED=0`), `0` (`-O`, identical), and `2` (`--negative` perturbed `w_min` test).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25552753

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25649074
