# Two-Sided Newton–Secant Root Bracketing and Chord-Slope Precision Bounds for Mean–MAD–Variance Third-Moment Envelopes

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.1 (January 2, 2027)
- **Website:** https://www.transoperability.com

## Contents
- `25413182_1.0.1.pdf` — compiled A4 manuscript
- `paper.tex` — LaTeX source
- `newton_secant.pdf` — 2-panel vector figure
- `make_figure.py` — figure generation script
- `verify_mmv_newton_secant.py` — AST-clean pure-`Fraction` dual-mode verifier (`16/16 ALL_CHECKS_PASSED`, `DIFF_BYTES=0`)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`

## Verification
```bash
python3 -I -B verify_mmv_newton_secant.py > out_norm.txt
python3 -O -I -B verify_mmv_newton_secant.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25878563
