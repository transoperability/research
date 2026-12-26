# Changelog

## [1.0.0] - 2026-12-17
- Exhausted all $7$ $S_4$-orbits of rank-$4$ $7\times 7$ binary Walsh pairs in $\mathbb{F}_2^4$ ($35{,}035$ pairs, $33$ distinct polynomials, $0$ irreducible septics), proving $n=5$ is the exact minimum ambient dimension for $7\times 7$ binary $S_7$ releases.
- Certified pure-$\mathbb{Z}$ $S_5$ quintic witnesses across $\mathbb{F}_5^2$, $\mathbb{F}_5^3$, and $\mathbb{F}_5^4$ with Dedekind factorization patterns $(5)$ and $(2,3)$, plus a negative projection control $\mathbb{F}_5^4 \to \mathbb{F}_5^1$.
- Verified `evidence/verify.py` under AST `(0, 0, 0, 0, 0, 0, 0)` and dual-mode `python3 -I -B` / `python3 -I -B -O` (0-byte diff).
- Compiled `paper/main.pdf` via 3-pass `pdflatex` with clean log and 150 DPI visual inspection.

## v1.0.0 (2026-12-17, Henry Chan Jung (B2AGI · TRANSOPERABILITY) REVISE repair)
- `paper/main.tex`: restored canonical author block (`Henry Chan Jung`, `B2AGI · TRANSOPERABILITY`, `ORCID 0009-0007-6512-3326`, homepages, `Version 1.0.0, 17 December 2026`, `Concept record: doi:10.5281/zenodo.24902505`) and `pdfauthor`.
- `evidence/verify.py` line 402: fixed stale comment (`|B|=5 to 4` -> `|B|=5 to 3`).
- Rebuilt `paper/main.pdf` (3 pp., 0 warnings, 0 overfull hbox).
