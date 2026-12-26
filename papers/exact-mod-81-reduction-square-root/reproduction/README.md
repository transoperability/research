# Exact Mod-81 Reduction, the Square-Root Law modulo 27, and a Kummer 3-Adic Valuation Theorem for the Odd-Cycle Luce-Mixture Laurent Tower

- **Version:** 1.0.0
- **Date:** 19 December 2026
- **Author:** Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Sites:** https://transoperability.com , https://transoperability.org

## Contents
- `paper/main.pdf`: 3-page A4 manuscript (compiled cleanly with 3-pass `pdflatex`).
- `paper/main.tex`: LaTeX source.
- `paper/fig_mod81_sqrt.pdf`: Vector figure showing agreement depth $v_3(y_k - \gamma_k)$ and Kummer excess valuation ($0 \le k \le 39$).
- `verification/verify_mod81_sqrt.py`: Standalone read-only pure-integer and pure-`Fraction` verifier (Python 3.9+, standard library only: `fractions`, `math`, `sys`).

## Quick Reproduction
```bash
python3 verification/verify_mod81_sqrt.py
python3 verification/verify_mod81_sqrt.py --negative-control neg1
python3 verification/verify_mod81_sqrt.py --negative-control neg2
python3 verification/verify_mod81_sqrt.py --negative-control neg3
```

## AI Use Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25405083
