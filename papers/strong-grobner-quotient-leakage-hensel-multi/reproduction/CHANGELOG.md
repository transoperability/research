# Changelog

## 1.0.2 (2026-12-21)
- Released as 1.0.2: version 1.0.1 was already published (10.5281/zenodo.25480336); this is candidate 1.0.1-rc2 under the next version number.
- Credited Theorem 3 to H. J. S. Smith (1861, Art. 17–18) and Butson & Stewart (1955) per post-release review of `10.5281/zenodo.25290487`.
- Updated Abstract item (3) and last sentence, Section 4 pre-theorem attribution, Theorem 3 header, and removed the unnecessary `all d_i != 0` condition (using `gcd(0,n)=n`).
- Clarified `d=2` in Table 1 row `Thm 2 (p^e)`.
- Removed disk write from `evidence/verify.py` (stdout-only verifier) and removed internal terms from metadata files.
- Added Crossref DOIs for Smith (1861) and Butson & Stewart (1955).
- Recompiled PDF and re-verified `evidence/verify.py` under `/usr/bin/python3 -I -B` and `-O`.

## 1.0.0 (2026-12-16)
- Proved coefficient-divisor leakage and strong Grobner basis characterization on scaled non-grid domains $T_a \subset (\mathbb{Z}/n\mathbb{Z})^2$.
- Proved exact Hensel root multiplicity $p^{e - \lceil e/d \rceil}$ and CRT $n^{1-1/d}$ unit-root blowup for $m$-claim polynomial batching over $\mathbb{Z}/n\mathbb{Z}$.
- Proved the general non-grid multivariate SNF kernel formula $\prod_{i=1}^M \gcd(d_i, n)$ and verified exhaustively on $\Omega_4$.
- Verified deterministically under `/usr/bin/python3 -I -B` and `-O` with 0-byte diff.
