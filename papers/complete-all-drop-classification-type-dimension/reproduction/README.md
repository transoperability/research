# Complete All-Drop Classification of Type-Dimension Excess for Minimal-Generator Apéry Sets, Unified Low-Drop Non-Multiplicity Optimality, and Elimination of the Non-Minimal Bonus at Drops 1 and 2

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** 0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0  
**DOI:** `10.5281/zenodo.25473471`  
**License:** CC-BY-4.0

## Overview

This repository contains the manuscript (`lowdropexact_1.0.0.pdf`), LaTeX source (`main.tex`), figure generator (`make_fig_lowdropexact.py`), citation metadata (`CITATION.cff`), and standalone exact rational/integer verifier (`verify_lowdropexact.py`) for the following results:

- **Theorem 2.1 (Exact Multiplicity Height-2 Infinite Families $\mathcal{L}_3(K)$ and $\mathcal{L}_4(K)$):** For every integer $K \ge 0$, $\mathcal{L}_3(K)$ ($m = \mu(S) = 2K + 9$) achieves $t(S) - e(S) = 1$ at $d = 3$ and $\mathcal{L}_4(K)$ ($m = \mu(S) = 2K + 14$) achieves $t(S) - e(S) = 2$ at $d = 4$, each at Apéry height $2$ with unique center $C^* = 4m$ and runner-up gap $\Delta = 2$.
- **Theorem 3.1 (Unified Non-Multiplicity Minimal-Generator Height-3 Families $\mathcal{L}_d^{\mathrm{nm}}(K)$):** For every $d \in \{2, 3, 4, 5\}$ and every $K \ge 0$, $\mathcal{L}_d^{\mathrm{nm}}(K)$ satisfies $\mu(S) = m - 1 < m \in \operatorname{MinGen}(S)$, $d_m(S) = d$, $t(S) - e(S) = d - 2$, $C^* = 4m$, and $\Delta \ge 2$.
- **Corollary 3.2 (Complete All-$d$ Classification and Zero Low-Drop Non-Multiplicity Penalty):** Determines $T_{\max}^{\mathrm{mult}}(d) = T_{\max}^{\mathrm{mingen}}(d)$ for every integer $d \ge 1$ ($d - 2$ for $1 \le d \le 5$ and $\lfloor(d^2 - 4d + 2)/2\rfloor$ for $d \ge 5$) and proves $T_{\max}^{\mathrm{non\text{-}mult, mingen}}(d) = d - 2$ for all $1 \le d \le 5$.
- **Lemma 4.1 and Theorem 4.2 ($w_{\rho(0)}$ Exclusion Lemma and Elimination of the $\delta_m = 0$ Bonus at $d = 1, 2$):** Proves that $w_{\rho(0)} \in U \setminus \{0\}$ has no decomposition $x + y$ with $x, y \in M$ whenever $0 \in U$ and $m \nmid C^*$, and deduces $T_{\max}^{\mathrm{non\text{-}min}}(1) = -1$ (attained by $S = \langle 3, 5, 7 \rangle, m = 6$) and $T_{\max}^{\mathrm{non\text{-}min}}(2) \le 0$.

## Reproducibility & Verification

`verify_lowdropexact.py` requires only Python 3 standard library modules (`fractions`, `sys`) with zero floating-point arithmetic and zero `assert` statements:

```bash
python3 -I -S -B verify_lowdropexact.py
python3 -O -I -S -B verify_lowdropexact.py
python3 -I -S -B verify_lowdropexact.py --full
python3 -I -S -B verify_lowdropexact.py --negative   # exits with code 2
```

Verify file integrity via:

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25473471
