# Pair-Sum Determinant Certificates, Universal Block-Splitting Rank-Lifts, Minimal Triple-Lifts, and the Complete Unconditional All-s Diagonal Strict-Floor Theorem on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0  
**DOI (placeholder):** `doi:10.5281/zenodo.25467196`

## Summary

This release closes the final remaining regime of the two-positive diagonal strict-floor theorem on the Lorentz cut-cone boundary (`s >= 3`, `gcd(Q, d) = 1`) via three interlocking mechanisms:
1. **Universal (s + 2)-Orbit Pair-Sum Determinant Theorem (Theorem 1):** Exact closed-form determinant `|det Phi| = 2 * v_i * v_k * (d - 1) * prod_j (q_j - 1) > 0` whenever `d | sum_j v_j q_j`, `S = W/d >= 2`, and `v_i + v_k <= d`.
2. **Universal Block-Splitting Rank-Lift Theorem (Theorem 2):** Lifts any full-rank-4 two-block realization `(u_1, u_2; 1, c)` with `1 <= c <= d`, `gcd(u_1, u_2, c) = 1`, and `max(u_1, u_2) < q_k` directly to full rank `s + 2` with identical height via `B = 1` and `B = 2` swap-cancellation.
3. **Minimal Triple-Lift Theorem (Theorem 3):** Resolves the odd three-prime-factor boundary (`d >= 105`) with `S <= floor(Q/3)` and `H <= floor(Q/2) - 1`.

Combined with the non-coprime theorem (`gcd(Q, d) >= 2`, all `s >= 2`) and the coprime two-block theorem (`s = 2`), this yields the **Complete Unconditional All-s Diagonal Strict-Floor Theorem (Corollary 1)**: `H*(d, d; q_1, ..., q_s) <= floor(Q/2)` for every `d >= 4`, every `s >= 2`, and every `Q > 2d`, with zero exceptions.

## Contents

- `main.pdf` — Compiled 5-page manuscript (A4, PDF 1.5).
- `main.tex` — Complete LaTeX source.
- `fig_multinegcoprime.pdf` — Two-panel verification figure generated from the exact audit data.
- `verify_multinegcoprime.py` — Pure-rational Python standard-library verifier (`fractions.Fraction` and `sys` only; zero floats, zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Exact verification commands, outputs, exit codes, and environment record.
- `SHA256SUMS.txt` — SHA-256 digests of all bundle files.

## Verification

Run the exact rational verifier in normal, optimized, and negative-control modes:

```bash
python3 -I -S -B verify_multinegcoprime.py
python3 -I -S -B -O verify_multinegcoprime.py
python3 -I -S -B verify_multinegcoprime.py --negative
```

- Normal and optimized modes exit with code `0` and produce byte-identical stdout, certifying 3,202 coprime multi-negative partitions (Suite 1: 2,735; Suite 2: 267; Suite 3: 200) with zero failures.
- `--negative` exits with code `2` after confirming the genuine Branch 4 control `(105, 105; 72, 80, 77)` (`Q = 229`, 0 Branch 1–2 hits, `q_max = 80 <= 114`) is closed by the minimal triple-lift `v = (35, 21, 15)`, `u = (1, 50)` (`H = 50`, `|det Phi| = 65170297920`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467196
