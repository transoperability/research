# Universal Rational Crossover, Lower-Wall Cusp Impossibility, and Dual-Vanishing Width Envelope for Bounded Third Central Moments

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.3 (22 December 2026)

## Contents
- `paper.tex` — LaTeX source for the 3-page A4 manuscript
- `fig1_dual_vanishing.pdf` — Two-panel vector figure (crossover peak and comparison function)
- `verify_mmv_dual_vanishing.py` — Standalone exact rational verifier (`fractions.Fraction`, `math.isqrt`, `sys`; zero floats, zero asserts)
- `CHANGELOG.md` — Release history (including post-release review corrections in 1.0.2 and 1.0.3)
- `CITATION.cff` — Citation metadata
- `RUN_RECORD.txt` — Verifier execution summary
- `SHA256SUMS` — SHA-256 checksums for packaged source files

## Reproducing the Exact Verification
```bash
python3 -I -B verify_mmv_dual_vanishing.py
python3 -I -B -O verify_mmv_dual_vanishing.py
python3 -I -B verify_mmv_dual_vanishing.py --negative
```
Expected exit codes: `0` (normal), `0` (`-O`), and `2` (`--negative` perturbed crossover test).

Previous public version DOI: https://doi.org/10.5281/zenodo.25510390

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25545526
