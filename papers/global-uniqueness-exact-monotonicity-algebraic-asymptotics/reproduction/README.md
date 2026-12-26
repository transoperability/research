# Global Uniqueness, Exact Monotonicity, and Algebraic Asymptotics of the Odd-Cycle Luce-Mixture Trisecant Curve

- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- ORCID: https://orcid.org/0009-0007-6512-3326
- Websites: https://www.transoperability.com/ · https://www.transoperability.org/
- Version: 1.0.0 (19 December 2026)
- Primary literature: Elchin Suleymanov (2026), arXiv:2612.24954v1

## Contents
- `paper/main.pdf`: Typeset manuscript (5 pages, A4, 366555 bytes, SHA-256 `47f6e307ed78f747b41b8e765e820869e654d27e41285a77cb15aeb30a5b30ab`).
- `paper/main.tex`: Complete LaTeX source.
- `verification/verify_odd_cycle_uniqueness.py`: Pure-`Fraction` + `math.isqrt` verifier (zero floats).
- `RUN_RECORD.md`: Exact build and dual-mode verification log.
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: Integrity checksums for all payload files.

## Reproduction
```bash
python3 -I -B verification/verify_odd_cycle_uniqueness.py
python3 -I -B -O verification/verify_odd_cycle_uniqueness.py
python3 -I -B verification/verify_odd_cycle_uniqueness.py neg1
```

## Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25405124
