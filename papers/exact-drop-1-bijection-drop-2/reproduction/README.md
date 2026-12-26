# Exact Drop-1 Bijection, the Drop-2 Type Ceiling ($t \le e$), and Universal Quadratic-in-$d$ Type Rigidity on Positive Syzygy Boxes

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.0 (`doi:10.5281/zenodo.25466944`)
- **License:** CC-BY-4.0

## Overview

This release package contains the manuscript, vector figure, citation metadata, and standalone exact rational verifier for `SELF-25357858-DROPTYPECEIL`.

### Main Results
1. **Exact Drop-1 Bijection & Level Uniqueness (Theorem 2.2):** Whenever $d_m(S) = 1$, $e(S) = t(S) + 1$ holds with exact equality, the optimal level $\delta \in S$ is unique with $\delta = g_F(S) + \min(G(S) \setminus \{m\})$ and $m \mid \delta$, and $g \mapsto \delta - g$ is a bijection from $G(S) \setminus \{m\}$ onto $\operatorname{PF}(S)$.
2. **Exact Drop-2 Type Ceiling & Odd-Generator Band (Theorem 3.3):** Whenever $d_m(S) = 2$, $t(S) \le e(S)$ universally; for every shifted-regime pair ($m \nmid \delta$, including every odd $m$), $w^* = w_{\delta \bmod m} \in G(S) \setminus \{m\}$ and $t(S) + 1 \le e(S) \le t(S) + 2$; equality $t(S) = e(S)$ occurs exclusively in the even-midline regime ($m$ even, $m \mid \delta$).
3. **Universal Quadratic-in-$d$ Type Rigidity (Theorem 4.1):** For every $d = d_m(S) \ge 1$, $t(S) \le e(S) - 1 + \max(d - 1, \binom{d-1}{2})$, proving that unlike $e(S)$ (which collapses to $+\infty$ at $d=3$ for fixed $t$), the type $t(S)$ never collapses at any fixed drop $d \ge 1$.
4. **Sharp Two-Parameter Families (Theorem 5.1):** Explicit families $F_{k,\ell}$ ($d=2, e=t=k$) and $H_{k,\ell}$ ($d=3, e=k, t=k+1$) for all $k \ge 4, \ell \ge 1$ (sharp at $k \ge 4$ by Herzog's theorem $e=3 \implies t \le 2$).

## Reproducibility & Verification

Run the standalone pure-`Fraction` verifier (Python 3 standard library only, zero floating-point arithmetic):

```bash
python3 -I -S -B verify_droptypeceil.py
python3 -I -S -B -O verify_droptypeceil.py
python3 -I -S -B verify_droptypeceil.py --negative   # expected exit code 2
python3 -I -S -B verify_droptypeceil.py --full       # exhaustive g_F <= 18 census (1,654 semigroups, 11,373 pairs)
```

## Package Contents
- `droptypeceil_1.0.0.pdf` — compiled manuscript
- `main.tex` — LaTeX source
- `fig_droptypeceil.pdf` — vector 2-panel figure
- `make_figure.py` — figure generation script
- `verify_droptypeceil.py` — exact rational verifier
- `CITATION.cff` — citation metadata
- `README.md` — this file
- `SHA256SUMS.txt` — SHA-256 checksums for all archive files

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466944
