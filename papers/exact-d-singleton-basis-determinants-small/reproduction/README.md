# Exact-d Singleton-Basis Determinants, Small-Q Large-Block Certificates, the Complete All-Q Diagonal Strict-Floor Theorem, and the Exact Global Constant c* = 3/5 on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0  
**DOI (placeholder):** `doi:10.5281/zenodo.25467516`

## Summary

This release resolves the small-Q finite-sum regime (`Q <= 2d`) for two-positive diagonal partitions on the Lorentz cut-cone boundary and determines the exact global symmetric height-ratio constant across all `d >= 2`, `s >= 2`, and `q in Z_{>= 2}^s`:
1. **Exact-d Singleton-Basis Determinant Theorem (Theorem 1):** Certifies `|det Phi| = 2 Q_I (d - Q_I)(d - 1)^2 prod_{j != k}(q_j - 1) > 0` at height `H = d` whenever `q_k = d` and `2 <= Q_I = Q - d <= d - 1`.
2. **Small-Q Large-Block Four-Orbit Determinant Theorem (Theorem 2):** Certifies `|det Phi| = 2 u_1 u_2 c^2 (d - c)^2 (Q_rest - 1) > 0` whenever `q_s > d` and `S = (c q_s + Q_rest)/d >= d + 2`, lifting directly to full rank `s + 2` at height `H <= d`.
3. **Complete Unconditional Small-Q Diagonal Floor Theorem (Theorem 3):** Establishes `H*(d, d; q_1, ..., q_s) <= d` for every `d >= 2`, `s >= 2`, and `Q <= 2d` with zero exceptions, sharp for every `d >= 3` at `(d, d; q_1, d)` with `gcd(q_1, d) = 1`.
4. **Complete All-Q Diagonal Strict-Floor Theorem and Global Constant c* = 3/5 (Corollary 1):** Establishes `H*(d, d; q) <= floor(max(2d, Q)/2)` for every `d >= 4`, `s >= 2`, and all `Q` (no threshold), and proves `max H*(d, d; q)/max(2d, Q) = 3/5`, attained uniquely at `(2, 2; 2, 3)`.

## Contents

- `main.pdf` — Compiled 5-page manuscript (A4, PDF 1.5).
- `main.tex` — Complete LaTeX source.
- `fig_smallqconst.pdf` — Two-panel verification and global spectrum figure.
- `verify_smallqconst.py` — Pure-rational Python standard-library verifier (`fractions.Fraction` and `sys` only; zero floats, zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Exact verification commands, outputs, exit codes, and environment record.
- `SHA256SUMS.txt` — SHA-256 digests of all bundle files.

## Verification

```bash
python3 -I -S -B verify_smallqconst.py
python3 -I -S -B -O verify_smallqconst.py
python3 -I -S -B verify_smallqconst.py --negative
```

- Normal and optimized modes exit with code `0` and produce byte-identical stdout, auditing 3,428 small-Q partitions plus 118 three-block rank-lifts with zero failures.
- `--negative` exits with code `2` after confirming both the unique global maximizer `(2, 2; 2, 3)` (`H* = 3`, ratio `3/5`) and the sharp small-Q lower bound `(7, 7; 6, 7)` (`H* = 7`, `|det Phi| = 2160`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467516
