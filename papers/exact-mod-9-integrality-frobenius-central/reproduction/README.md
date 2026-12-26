# Exact Mod-9 Integrality and a Frobenius Central-Binomial Congruence for the Odd-Cycle Luce-Mixture Laurent Tower

- **Version:** 1.0.0
- **Date:** 19 December 2026
- **Author:** Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Sites:** https://transoperability.com , https://transoperability.org

## Contents
- `paper/main.pdf`: 3-page A4 manuscript (compiled cleanly with 3-pass `pdflatex`).
- `paper/main.tex`: LaTeX source.
- `paper/fig_mod3_frobenius.pdf`: Vector figure showing mod-3 block constancy and 3-adic Kummer excess ($0 \le k \le 39$).
- `verification/verify_mod3_frobenius.py`: Standalone read-only pure-integer and pure-`Fraction` verifier (Python 3.9+, standard library only: `fractions`, `math`, `sys`).

## Quick Reproduction
```bash
python3 verification/verify_mod3_frobenius.py
python3 verification/verify_mod3_frobenius.py --negative-control neg1
python3 verification/verify_mod3_frobenius.py --negative-control neg2
python3 verification/verify_mod3_frobenius.py --negative-control neg3
```

## AI Use Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25405055
