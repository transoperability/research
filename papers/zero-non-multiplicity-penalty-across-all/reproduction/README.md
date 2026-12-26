# Zero Non-Multiplicity Penalty Across All Symmetry Drops in Numerical Semigroup Type-Dimension Bounds

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** 0009-0007-6512-3326  
**Version:** 1.0.1 (`doi:10.5281/zenodo.25479852`)  
**Previous version:** `10.5281/zenodo.25472889` (1.0.0)

## Summary of Results

This release package contains the manuscript (`nmzero_1.0.1.pdf`), LaTeX source (`main.tex`), figure generator (`make_fig_nmzero.py`), exact rational/integer verifier (`verify_nmzero.py`), citation metadata (`CITATION.cff`), and cryptographic checksums (`SHA256SUMS.txt`).

Key verified results (matching theorem numbering in the compiled PDF):

- **Theorem 2.1 (`N_5^{odd}(B_q, K)`, odd `d = 2q + 1 >= 5`):** Explicit height-5 boundary-buffered Sidon family with `mu(S) = m - 1 < m in MinGen(S)`, unique center `C* = 6m`, runner-up gap `Delta = 4q + 8`, and exact excess `t(S) - e(S) = (d^2 - 4d + 1)/2 = T*(d)` (zero non-multiplicity penalty).
- **Lemma 2.2:** Kunz subadditivity and non-multiplicity (`mu(S) = m - 1 < m in MinGen(S)`) for `N_5^{odd}(B_q, K)`.
- **Theorem 3.1 (`N_4^{even}(B_q, K)`, even `d = 2q + 2 >= 6`):** Explicit height-4 self-buffering Sidon family with `mu(S) = m - 1 < m in MinGen(S)`, unique center `C* = 6m - 1`, runner-up gap `Delta = 4q + 6`, and exact excess `t(S) - e(S) = (d^2 - 4d + 2)/2 = T*(d)` (zero non-multiplicity penalty).
- **Proposition 3.2 (Fixed-Drop Infinite Lifting):** Incrementing `K -> K + 1` shifts `(m, mu, e, t) -> (m + 2, mu + 2, e + 2, t + 2)` while preserving `d`, `t - e`, maximum height, and `Delta`.
- **Lemma 3.3:** Kunz subadditivity and self-buffering non-multiplicity for `N_4^{even}(B_q, K)`.
- **Corollary 4.1 (Grand Unification Across All `d >= 1`):** `T_max^{non-mult, mingen}(d) = T_max^{mult}(d) = T_max^{mingen}(d) = T*(d)` for every integer `d >= 1`, improving the prior height-3 non-multiplicity bound `floor((d - 6)^2 / 2)` by exactly `+4d - 17` for every `d >= 6`.

## Verification

Run the standalone pure-integer/`fractions.Fraction` verifier (zero external dependencies, zero floating-point arithmetic, zero `assert` statements):

```bash
python3 -I -S -B verify_nmzero.py
python3 -O -I -S -B verify_nmzero.py
python3 -I -S -B verify_nmzero.py --full
python3 -I -S -B verify_nmzero.py --negative   # exits with code 2
```

Verify checksums:

```bash
sha256sum -c SHA256SUMS.txt
```

## Build Record

- **Tool:** `pdflatex` (pdfTeX-1.40.24)
- **CreationDate:** Mon Dec 21 08:20:04 2026 UTC
- **Pages:** 8
- **Byte size:** 386,936 bytes
- **PDF SHA-256:** `4b045c519ad9c74ed989ba8e3b8e23dd296033d9baec9d00268e0e632ff7fd7f`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25479852
