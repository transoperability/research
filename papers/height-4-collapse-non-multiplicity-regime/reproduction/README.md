# Height-4 Collapse of the Non-Multiplicity Regime: Exact Midpoint-Buffered Realization Across All Symmetry Drops

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** 0009-0007-6512-3326  
**Version:** 1.0.0 (`doi:10.5281/zenodo.25474109`)

## Summary of Results

This release package contains the manuscript (`height4odd_1.0.0.pdf`), LaTeX source (`main.tex`), figure generator (`make_fig_height4odd.py`), exact rational/integer verifier (`verify_height4odd.py`), citation metadata (`CITATION.cff`), and cryptographic checksums (`SHA256SUMS.txt`).

Key verified results (matching theorem numbering in the compiled PDF):

- **Theorem 2.1 (`N_4^{odd}(B_q, K)`, odd `d = 2q + 3 >= 5`, `q >= 1`):** Explicit 8-interval midpoint-buffered height-4 non-multiplicity family with `mu(S) = m - 1 < m in MinGen(S)`, `max H = 4`, unique center `C* = 6m - 1`, runner-up gap `Delta = 4q + 10`, and exact excess `t(S) - e(S) = (d^2 - 4d + 1)/2 = T*(d)` (zero non-multiplicity penalty at height 4).
- **Lemma 2.2 (Kunz Closure and Triple-Sum Buffer Sufficiency):** Proves Kunz closure and explains why `M_2 = 2*max(X_L) + 2` is necessary and sufficient to prevent triple-sum non-maximality of `X_L + X_L`.
- **Proposition 2.3 (Midpoint-Coupled Infinite Lifting):** Incrementing `K -> K + 1` induces the exact shift `(m, mu, e, t) -> (m + 2, mu + 2, e + 1, t + 1)` while preserving `d`, `t - e`, `max H = 4`, and `Delta = 4q + 10`.
- **Theorem 3.1 (Universal Height-4 Sufficiency Across All `d >= 1`):** `T_max^{non-mult, mingen, h <= 4}(d) = T_max^{non-mult, mingen}(d) = T_max^{mult}(d) = T_max^{mingen}(d) = T*(d)` for every integer `d >= 1`, unifying both odd and even parities under the single center `C* = 6m - 1` for all `d >= 5`.

## Verification

Run the standalone pure-integer/`fractions.Fraction` verifier (zero external dependencies, zero floating-point arithmetic, zero `assert` statements):

```bash
python3 -I -S -B verify_height4odd.py
python3 -O -I -S -B verify_height4odd.py
python3 -I -S -B verify_height4odd.py --full
python3 -I -S -B verify_height4odd.py --negative   # exits with code 2
```

Verify checksums:

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25474109
