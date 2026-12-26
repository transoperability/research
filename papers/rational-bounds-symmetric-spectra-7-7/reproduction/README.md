# Rational Bounds for Symmetric Spectra of 7x7 Locally Positive Semidefinite Matrices

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`)
- **Version:** `1.0.1`
- **Date:** 2026-12-24
- **Concept DOI:** `10.5281/zenodo.25578798`
- **Previous public version (1.0.0):** `10.5281/zenodo.25578799`
- **License:** CC-BY-4.0 (manuscript & documentation) / MIT (verification script)

## Overview

This release package contains the revised manuscript (`main.tex`, `main.pdf`), exact rational verification script (`scripts/verify_n7_lpsd_bounds.py`), revision log (`CHANGELOG.md`), citation metadata (`CITATION.cff`), execution record (`RUN_RECORD.md`), and integrity manifest (`SHA256SUMS.txt`) for *Rational Bounds for Symmetric Spectra of 7x7 Locally Positive Semidefinite Matrices* (Version 1.0.1).

The manuscript establishes exact rational upper bounds and algebraic or linear programming lower bounds for the three open 7x7 locally positive semidefinite (LPSD) triples $(n,d,k) \in \{(7,2,2), (7,3,2), (7,2,3)\}$ left open by Acevedo, Blekherman, Debus, Lee, and Riener (`arXiv:2608.15444v3` and `arXiv:2612.26932v1`).

## Key Files & Verified Integrity

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `main.pdf` (9 pages) | 383,653 | `d406c0909781c0ccf72a6bfd990989b6a313c8ab3f22ccde2df2defdcbbae07e` |
| `main.tex` | 34,633 | `70b41f69deff2b76e9783d6fc2e430f7fdc95af9c65f9968b8ec78607d345f6d` |
| `scripts/verify_n7_lpsd_bounds.py` | 11,278 | `86fec96c597d4a7e6ef7cb3a87aa052d55d9ddd6c3722276404fbe385a68f4a7` |

Full checksums for all files in the archive are recorded in `SHA256SUMS.txt`.

## Verification Scope & Reproduction

`scripts/verify_n7_lpsd_bounds.py` uses only the Python standard library (`fractions.Fraction` and exact integer arithmetic, zero floating-point operations) to check the four finite rational certificates and polynomial evaluations in Theorems 1–4:

1. `(7,2,2)` rational Parseval frame $U_{722}$ achieving $\alpha = 133/250$ ($t = -117/133$), beating the regular 7-gon benchmark via the truncated Maclaurin bound $T_4(9/20)$, with all 21 principal $2 \times 2$ minors strictly positive.
2. `(7,3,2)` rational Parseval frame $U_{732}$ achieving $\alpha = 37/50$ ($t = -13/37$), beating the regular 7-gon benchmark, with the equivalent $2 \times 2$ dual Gram criterion $(37/50)I_2 - A_J A_J^\top \succ 0$ strictly positive across all 35 triples $J \subset \{1,\dots,7\}$.
3. `(7,2,3)` cube-axes-and-diagonals frame $U_{723}$ achieving $\alpha = 2/3$ ($t = -1/2$) with 18 tight and 3 strict principal $2 \times 2$ minors, $\operatorname{rank}(P \circ P) = 6$, and nullvector $w = (2,2,2,-1,-1,-1,-1)^\top$.
4. Equal-norm `(7,2,3)` degree-4 Delsarte polynomial $f(x) = \frac{15}{4}P_2(x) + \frac{56}{25}P_4(x)$ establishing $c > 27/50$ ($\alpha_{\mathrm{eq}}(7,2,3) > 33/50$, $t_{\mathrm{eq}}(7,2,3) > -17/33$).

Analytical lower-bound arguments (pair-sum and triple-sum lower bounds, the general $(n,2,k)$ row-sum lemma, Gerzon-bound strictness, Schoenberg positive-definiteness, and the analytic inequalities $\pi/7 < 9/20$ and $\cos x > 1 - x^2/2 + x^4/24 - x^6/720$) are proved analytically in Sections 2–4 of the manuscript.

### Commands

```bash
python3 -I -S -B -W error scripts/verify_n7_lpsd_bounds.py
python3 -O -I -S -B -W error scripts/verify_n7_lpsd_bounds.py
python3 -I -S -B -W error scripts/verify_n7_lpsd_bounds.py --negative
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25651099
