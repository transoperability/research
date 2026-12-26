# Universal Unit-Weight Full-Rank Realizability, Exact 1/P and 1/r Asymptotic Height Laws, and Complete Sharp Half-Sum Characterization for p = (3, 3) on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Date:** December 2026  

## Overview

This archive accompanies the manuscript *Universal Unit-Weight Full-Rank Realizability, Exact $1/P$ and $1/r$ Asymptotic Height Laws, and Complete Sharp Half-Sum Characterization for $p = (3, 3)$ on the Lorentz Cut-Cone Boundary*. It establishes:

1. **Theorem 1 (Universal Unit-Negative-Weight Full-Rank Theorem and Exact $1/P$ Law):** Whenever $\sum_{i=1}^r p_i u_i = Q$ admits any positive integer solution $u \in \mathbb{Z}_{\ge 1}^r$, the unit-weight pair $(u; \mathbf{1}_s)$ is automatically full-rank with $H^*(p; q) \le \max_i u_i \le \lfloor (Q - 2)/2 \rfloor < Q/2$. Combined with the Frobenius coin theorem, this yields $\lim_{Q \to \infty,\, g \mid Q} H^*(p; q)/Q = 1/P$ uniformly over all $s \ge 2$ and $q \in \mathbb{Z}_{\ge 2}^s$ ($g := \gcd(p_1, \dots, p_r)$).
2. **Lemma 2 & Theorem 2 (Modular Quadratic Superadditivity and Exact $1/r$ Law):** Proves the closed-form identity $\rho_{12}(d - \rho_{12}) - \rho_1(d - \rho_1) - \rho_2(d - \rho_2) = -2\min(\rho_1\rho_2, (d-\rho_1)(d-\rho_2)) < 0$ and establishes $\lim_{q_s \to \infty,\, \gcd(d, q_s)=1} H^*(d^r; d^{s-1}, q_s)/Q = 1/r$, revealing an exact factor-of-$d$ arithmetic phase transition relative to $1/(rd)$ on $d \mid Q$ and a general-$d$ quadratic-profile collision obstruction.
3. **Theorem 3 (Complete Sharp Half-Sum Characterization for $p = (3, 3)$):** For every $s \ge 2$ and $Q \ge 7$, $H^*(3, 3; q) \le \lceil Q/6 \rceil$ when $3 \mid Q$, and $H^*(3, 3; q) \le \lfloor Q/2 \rfloor$ when $3 \nmid Q$ except uniquely on $q = (3, 6m+4)$ where $H^* = (Q+1)/2$.

## Archive Contents

- `main.tex` — Complete LaTeX source of the 8-page manuscript.
- `main.pdf` — Compiled 8-page PDF manuscript.
- `fig_unit_weight.pdf` — Vector figure illustrating the $1/P$ vs. $1/r$ phase transition and mod-5 collision geometry.
- `verify_unit_weight.py` — Pure standard-library exact rational verifier (`fractions.Fraction` and `sys` only; zero floats, zero `assert` statements; 1,115 full-rank certificates, 1,015 Lemma 2 identities, plus mod-5 collision falsification control).
- `CITATION.cff` — Citation metadata file.
- `README.md` — This file.
- `RUN_RECORD.txt` — Exact verification output and PDF metadata record.
- `SHA256SUMS.txt` — SHA-256 checksums of the archive files.

## Reproducing the Exact Rational Verification

```bash
python3 -I -S -B verify_unit_weight.py
python3 -I -S -B -O verify_unit_weight.py
python3 -I -S -B verify_unit_weight.py --negative
```

The first two commands produce byte-identical stdout and exit with code `0`; the `--negative` control reproduces the general-$d$ mod-5 quadratic-profile collision on `(5, 5; 5, 8)` at `u=(4, 5), v=(1, 5)` (`col_1 == col_3`, `rank = 3 < 4`) and exits with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467576
