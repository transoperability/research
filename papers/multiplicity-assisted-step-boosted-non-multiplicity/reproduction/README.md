# Multiplicity-Assisted Step-Boosted Non-Multiplicity Type Explosion, Super-Linear Excess for All d >= 9, Exact Gap Rigidity, and Zero-Shift All-K Fixed-Drop Lifting

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** 0009-0007-6512-3326
**Version:** 1.0.2 | **DOI:** `doi:10.5281/zenodo.25547438` | **Previous version:** `doi:10.5281/zenodo.25511165`
**License:** CC-BY-4.0

## Overview

This release package contains the manuscript, LaTeX source, vector figure, and zero-dependency exact pure-integer / `fractions.Fraction` verifier proving:

1. **Theorem 2.2 (Multiplicity-Assisted Family $W^{\mathrm{nm}}_{h,b}$):** Exact closed-form invariants $m = (h+2)(b+2)$, $\mathrm{mult}(S) = m - 1 < m$, $e = h + b + 2$, $t = (h+1)(b+1)$, $g_F = 2m - 3$, $d_m = h + b + 3 = e + 1$, and symmetric excess $t - e = hb - 1$ for all $h \ge 2, b \ge 2$.
2. **Theorem 3.1 (Sharpened Quarter-Quadratic Bound & All $d \ge 9$ Universality):** $T_{\max}^{\mathrm{non\text{-}mult}}(d) \ge \lfloor (d^2 - 6d + 5)/4 \rfloor > d - 2$ for every $d \ge 9$, strictly beating the prior $Q^{*,\mathrm{nm}}_{h,b}$ bound by $\lfloor (d - 1)/2 \rfloor \ge 5$ at every $d \ge 11$, with first super-linear member in the family $W^{\mathrm{nm}}_{3,3}$ ($d = 9, m = 25, \mathrm{mult} = 24, e = 8, t = 16$).
3. **Theorem 4.2 (Exception-Free Gap Rigidity):** Exact runner-up gap $\Delta_m(W^{\mathrm{nm}}_{h,b}) = \min(h + 1, b + 1)$ for every $h \ge 3, b \ge 3$ (zero exceptions), yielding $\Delta_m = \lfloor (d - 1)/2 \rfloor$ for all $d \ge 9$.
4. **Theorem 4.3 (Zero-Shift All-$K$ Fixed-Drop Lifting):** At $h = 2$ ($C^* = 5m$), explicit all-$K$ lifting $\mathcal{L}_K(W^{\mathrm{nm}}_{2,b})$ ($b \ge 2, K \ge 1$) preserves fixed drop $d_M = b + 5$ and invariant excess $t - e = 2b - 1$ (super-linear for all $d \ge 10$) with $e(\mathcal{L}_K) = (b + 4) + (K - 1)(m - 1) \to \infty$.

## Changes from Version 1.0.1

Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25511165`):
- Qualified the Abstract opening claim and removed the unqualified "smallest witness" wording for $W^{\mathrm{nm}}_{3,3}$.
- Replaced Open Question 1 with explicit low-drop non-multiplicity examples at $d_m = 8$ and $d_m = 6$.
- Repaired the boundary-case proof of Theorem 2.2(d) (analytic bound for $\max(h, b) \ge 8$ plus exact verification of all 11 remaining boundary pairs in `verify_nmstepboost.py`) and replaced the uniqueness proof in Theorem 4.3 with a self-contained $K \mid C$ vs. $K \nmid C$ case analysis.

## Verification

```bash
python3 -I -S -B verify_nmstepboost.py
python3 -O -I -S -B verify_nmstepboost.py
python3 -I -S -B verify_nmstepboost.py --negative   # exits with code 2 (4/4 traps caught)
python3 -I -S -B verify_nmstepboost.py --full       # 100 grid + 11 boundary + 33 witnesses + 24 lifts
```

## Archive Integrity

```bash
sha256sum -c SHA256SUMS.txt
```

Previous version (Version 1.0.1): https://doi.org/10.5281/zenodo.25511165

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547438
