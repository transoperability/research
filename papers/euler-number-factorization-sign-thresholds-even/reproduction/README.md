# Euler-number factorization and sign thresholds for even Catalan-triangle residues

Version `1.0.0` (2027-01-01) — Henry Chan Jung, B2AGI · TRANSOPERABILITY (`ORCID 0009-0007-6512-3326`, `www.transoperability.com`).

## Contents
- `catalan-residue-signs-1.0.0.pdf` (111521 bytes, 7 pages, A4, SHA-256 `0dde87c310ed6839a3e27f5e697c3644552c964469f579637f0107258ac22680`) — compiled manuscript.
- `main.tex` (23549 bytes, SHA-256 `9b64b229c148dfd124d40c446303d887584f2936149b15239754a3dae180febb`) — LaTeX source.
- `verify_catalan_residues.py` (15965 bytes, SHA-256 `9716738e090ba38f4bd473ff662d94747c3c5603788652be7639325573a4ee84`) — standalone exact pure-integer verifier (Python 3 standard library `sys` only).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Scope
Theorems 1–4 hold for all $j \ge 1$: Theorem 1 proves the exact Euler-number factorization $R_j(t) G_{(-1)^{j+1}}(t)$ where $R_j(t) = \prod_{0\le\ell,\,4\ell<2j+1} (1 - ((2j+1-4\ell)/4)^2 t)^{-2}$ is an explicit rational function with positive Taylor coefficients; Theorem 2 proves $(-1)^n g_n^{(+)} > 0$ and $G_+(t)G_-(t)=1$ (with $G_-$ sign alternation verified through degree $16$); Theorem 3 proves the positivity-band criterion on $L_s(j) > 0$; and Theorem 4 proves $L_s(j) > 0$ for $1 \le s \le 4j$ and hence $\rho_{m,j} > 0$ for all $j \le m \le 5j$. Theorem 5 certifies by exact pure-integer arithmetic the exact even sign thresholds $m^*(j) \in \{10,16,20,26,32,38,44,48,54,60\}$ ($1 \le j \le 10$, $j \le m \le 65$), alongside digamma pole brackets ($1 \le j \le 5$). Candidate prior preprint `aiXiv:2612.13829` is cited as unread and separated in scope.

## Verification
From the unpacked directory:
```sh
python3 -I -S -B -W error verify_catalan_residues.py
python3 -I -S -B -O -W error verify_catalan_residues.py
```
Both commands exit with code 0, produce empty stderr, and emit identical 266-byte stdout (SHA-256 `4e9a79516e3b11265c91819030d0145076c71ef6df8269c36bd34dbd07f455e5`) ending with `ALL_CHECKS_PASS`. Negative controls `--negative 1` through `--negative 4` each exit with code 1.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25868546
