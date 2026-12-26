# Simultaneous Denominator-Optimal Rational Enclosing Bracket Pairs and Semiconvergent Characterization for Mean-MAD-Variance Third-Moment Envelopes

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.0 (19 December 2026)

## Contents
- `paper.pdf` — Compiled 2-page A4 manuscript
- `paper.tex` — LaTeX source
- `fig1_optimal_pairs.pdf` — Vector figure (semiconvergent vs. large partial-quotient explosion & log-scale comparison)
- `verify_mmv_optimal_pairs.py` — Pure-`Fraction` / `isqrt` dual-mode verifier (0 floats, 0 asserts)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`

## Reproduction
```bash
python3 verify_mmv_optimal_pairs.py
python3 -O verify_mmv_optimal_pairs.py
python3 verify_mmv_optimal_pairs.py --negative   # exits with code 2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25417304
