# The Odd-Locality Sum-Free Third-Moment Barrier and Analytic Exclusion of [12,6,>=3] from Binary Linear Fixed-Point Codes

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.0 (16 December 2026, Preprint)

## Overview

This archive accompanies the preprint proving the **Odd-Locality Sum-Free Third-Moment Barrier** for binary linear fixed-point codes in $\mathcal{L}_w$ (odd $w \ge 3$). Key results:

1. **Odd-Locality Sum-Freeness (Lemma 2.1) & Exact Third-Moment Identity (Theorem 2.2):** For every odd $w \ge 3$, $T_3(U_w) = 0$ identically and $\sum_{x \neq 0} a_x^3 = t^2(t+3)2^{r-3}$.
2. **Pure-Integer Polynomial Barrier (Theorem 2.4):** Combining the exact third moment with an elementary $\ell_3 \le \ell_2$ cubic-variance bound excludes any $t$ with $\tilde{V} < 0$ or ($\tilde{G} > 0$ and $nm\tilde{V}^3 < \tilde{G}^2$).
3. **Analytic Exclusion of $[12,6,\ge 3]$ from $\mathcal{L}_3$ (Corollary 3.1):** Proves $A_3(C^\perp) \le 9 < 12$, resolving Open Question 4.1 of the Parseval--Simplex barrier preprints.
4. **Universal Odd-Locality Thresholds (Corollaries 3.2--3.3):** Excludes all $k \ge n/2$ ($n \le 13$ or $n = 15$) and all $k > n/2$ ($4 \le n \le 16$) from $\mathcal{L}_3$, and collapses the entire $r = 4$ redundancy level for $w \in \{5, 7\}$.

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF preprint.
- `verification/verify_sum_free_third_moment.py` — Pure-integer, argument-free, read-only Python verifier.
- `CITATION.cff` — Citation metadata.
- `RUN_RECORD.md` — Deterministic verification and build record.
- `SHA256SUMS` — SHA-256 integrity manifest.

## Reproducibility

```bash
python3 -I -B verification/verify_sum_free_third_moment.py
python3 -I -B -O verification/verify_sum_free_third_moment.py
```
Both runs produce byte-identical output ending in `ALL_CHECKS_PASSED`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421619
