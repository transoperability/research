# Exact Stieltjes-Markov-Krein Split Envelope for Bounded Third Central Moments

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326
Version: 1.0.1 (20 December 2026)

## Contents
- `SELF-24961794-H76_1.0.1.pdf` — Two-page A4 manuscript
- `paper.tex` — Complete LaTeX source
- `fig1_stieltjes_split.pdf` — Vector two-panel comparison figure
- `verify_mmv_stieltjes_split.py` — Exact rational verifier (`fractions.Fraction`, `math.isqrt`, `sys` only; zero floating-point literals, zero assert statements)
- `CHANGELOG.md` — Release notes
- `CITATION.cff` — Machine-readable citation metadata
- `RUN_RECORD.txt` — Reproduction record
- `SHA256SUMS` — SHA-256 checksums for all packaged files

## Verification
```bash
python3 -I -B verify_mmv_stieltjes_split.py
python3 -I -B -O verify_mmv_stieltjes_split.py
python3 -I -B verify_mmv_stieltjes_split.py --negative
```
Normal and `-O` modes exit with code `0` (`PASSED=22 FAILED=0`, identical output). Negative mode exits with code `2` (`PASSED=10 FAILED=12`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25443015
