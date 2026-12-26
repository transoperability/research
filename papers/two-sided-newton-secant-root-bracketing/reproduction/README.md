# Two-Sided Newton–Secant Root Bracketing and Chord-Slope Precision Bounds for Mean–MAD–Variance Third-Moment Envelopes

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.0 (19 December 2026)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `SELF-24961794-H60_1.0.0.pdf` — 2-page A4 compiled manuscript
- `paper.tex` — LaTeX source
- `newton_secant.pdf` — 2-panel vector figure
- `make_figure.py` — figure generation script
- `verify_mmv_newton_secant.py` — AST-clean pure-`Fraction` dual-mode verifier (`14/14 ALL_CHECKS_PASSED`, `DIFF_BYTES=0`)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`

## Verification
```bash
python3 verify_mmv_newton_secant.py > out_norm.txt
python3 -O verify_mmv_newton_secant.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25413182
