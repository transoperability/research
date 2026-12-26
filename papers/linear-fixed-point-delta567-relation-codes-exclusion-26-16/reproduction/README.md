# Exact Classification of Even-Weight Relation Codes for delta in {5, 6, 7}, the [7, 3, 4] Simplex Relation Type, and Analytic Exclusion of [26, 16, >= 3] from Binary Linear Fixed-Point Codes

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**ORCID:** 0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0 (16 December 2026)  
**License:** CC-BY-4.0 (manuscript & metadata) / MIT (verification script)

## Overview

This package contains the manuscript (`paper/main.tex`, `paper/main.pdf`) and standalone pure-integer verification script (`verification/verify_delta567_relation_codes.py`) proving:

1. **Theorem 2.1 (Exact Classification of Even-Weight Relation Codes for $\delta \in \{5, 6, 7\}$):** Every even-weight binary linear $[\delta, k_R, \ge 4]$ relation code $R(U_w^{(0)})$ belongs to one of $2$ types at $\delta=5$, $4$ types at $\delta=6$, and $6$ types at $\delta=7$, culminating in the unique $[7,3,4]$ simplex relation code (dual $[7,4,3]$ Hamming code with weight enumerator $(1,0,0,7,7,0,0,1)$).
2. **Proposition 2.2 (First-Moment Pigeonhole Infeasibility):** An exact algebraic criterion eliminating sparse low-weight relation types (including Type 7.II at $(10,26,3,7)$ for all $t \ge 18$) without second-moment optimization.
3. **Theorem 3.1 (Analytic Exclusion of $[26, 16, \ge 3]$ from $\mathcal{L}_3$):** Every $[26, 16, \ge 3]$ binary linear code satisfies $A_3(C^\perp) \le 25 < 26$, reducing $n_0(r=10)$ from $27$ to $26$.
4. **Corollary 3.2 (Tightened $r=9, 10$ Bounds):** $A_3 \le 21$ for $[19, 10, \ge 3]$, $A_3 \le 25$ for $[18, 9, \ge 3]$, $A_3 \le 28$ for $[25, 15, \ge 3]$, and $A_3 \le 46$ (with $t \in \{43, 44, 45\}$ excluded) for $[20, 10, \ge 3]$.

## Reproducibility

```bash
python3 -I -B verification/verify_delta567_relation_codes.py
python3 -I -B -O verification/verify_delta567_relation_codes.py
sha256sum -c SHA256SUMS
```

The verification script uses pure arbitrary-precision integer arithmetic (zero floats, zero `/` or `//` operators, zero `assert` statements, zero external dependencies, argument-free and read-only).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25322287
