# Quarter-Quadratic Non-Multiplicity Type Explosion, Super-Linear Excess for All d >= 11, and Exact Runner-Up Gap Rigidity

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** 0009-0007-6512-3326
**Version:** 1.0.0 | **DOI:** `doi:10.5281/zenodo.25467256`
**License:** CC-BY-4.0

## Overview

This release package contains the manuscript, LaTeX source, vector figure, and zero-dependency exact pure-integer / `fractions.Fraction` verifier proving:

1. **Theorem 2.2 (Asymmetric Shifted-Center Non-Multiplicity Family $Q^{*,\mathrm{nm}}_{h,b}$):** Exact closed-form invariants $e = h + b + 2$, $t = h(b + 1)$, $g_F = 2m - 3$, $d_m = h + b + 3 = e + 1$, and $t - e = (h - 1)b - 2$ with multiplicity $m - 1 < m$ for all $h \ge 4, b \ge 3$.
2. **Theorem 3.1 (Quarter-Quadratic Non-Multiplicity Explosion & All $d \ge 11$ Universality):** $\liminf_{d\to\infty} T_{\max}^{\mathrm{non\text{-}mult}}(d)/d^2 \ge 1/4$ and $t - e = \lfloor (d^2 - 8d + 8)/4 \rfloor > d - 2$ for every $d \ge 11$, with dual smallest witnesses $Q^{*,\mathrm{nm}}_{5,3}$ and $Q^{*,\mathrm{nm}}_{4,4}$ ($m = 31$, multiplicity $30$, $e = 10$, $t = 20$).
3. **Theorem 4.2 (Exact Runner-Up Gap Rigidity):** Exact closed-form height-$(2,2)$ shift spectrum $N_{22}(C^* \pm k)$ and exact runner-up gap $\Delta_m(Q^{*,\mathrm{nm}}_{h,b}) = \min(h, b + 1)$ for all $(h \ge 4, b \ge 4)$ and $(h \ge 5, b \ge 3)$, giving $\Delta_m = \lfloor (d - 2)/2 \rfloor$ for all $d \ge 11$.

## Verification

Run the standalone pure-Python verifier (Python 3, standard library only, zero floating-point arithmetic, zero `assert` statements):

```bash
python3 -I -S -B verify_nmquarterquad.py
python3 -O -I -S -B verify_nmquarterquad.py
python3 -I -S -B verify_nmquarterquad.py --negative   # exits with code 2 (4/4 traps caught)
python3 -I -S -B verify_nmquarterquad.py --full       # 110 grid + 9 boundary + 31 witnesses
```

## Archive Integrity

Verify checksums with:

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467256
