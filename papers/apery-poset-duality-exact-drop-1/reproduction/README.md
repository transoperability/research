# Apéry Poset Duality, Exact Drop-1 Rigidity ($e = t + 1$), and the Collapse of the Irreducible $3$-Plateau for General Numerical Semigroups on Positive Syzygy Boxes

**Author:** Henry Chan Jung (`ORCID 0009-0007-6512-3326`)  
**Affiliation:** B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`)  
**Version:** `1.0.2` | **DOI:** `10.5281/zenodo.25546716` (placeholder) | **Previous public version (1.0.1):** `10.5281/zenodo.25511138` | **Version 1.0.0:** `10.5281/zenodo.25457758` | **Concept:** `10.5281/zenodo.25457757` | **License:** CC-BY-4.0

## Overview

This repository contains the manuscript source, compiled PDF, publication figure, and exact rational verification script for:

1. **Universal Drop-1 Poset-Duality Classification (Theorem 2.1 & Corollary 2.2):** For every primitive numerical semigroup $S(a) = \langle a_0, \dots, a_{e-1}\rangle$ and every nonzero $m \in S(a)$, the minimum one-step hole-burst drop obeys $\Delta_m(a) \ge 1$. For a minimal generator $m = a_k$, equality $\Delta_{a_k}(a) = 1$ holds if and only if the nonzero Apéry set $A^* = \mathrm{Ap}(S(a), a_k)\setminus\{0\}$ is palindromic ($A^* = (M + w_1) - A^*$, where $w_1 = \min(A^*)$), attained uniquely at the positive shift $t = +w_1 > 0$. In that event, $\phi(w) = M + w_1 - w$ is an exact poset anti-automorphism of $(A^*, \le_S)$ sending $\mathrm{Minimals}_{\le_S}(A^*) = \{a_0, \dots, a_{e-1}\}\setminus\{a_k\}$ bijectively onto $\mathrm{Maximals}_{\le_S}(A^*) = \mathrm{PF}(S(a)) + a_k$, forcing $\mathrm{PF}(S(a)) = \{g_F(a) + w_1 - a_j : j \neq k\}$ and the exact type-embedding rigidity $e(S(a)) = t(S(a)) + 1$. Consequently, every numerical semigroup with $e(S(a)) \neq t(S(a)) + 1$ obeys $\Delta_{a_k}(a) \ge 2$ on every minimal generator.
2. **Collapse of the Irreducible $3$-Plateau for Reducible Semigroups (Theorem 3.1):** Whereas irreducible numerical semigroups (symmetric or pseudo-symmetric) obey $\Delta_{\min}^{\mathrm{irr}}(e, t) = \min(3, e - t)$, the $3$-plateau collapses back to $2$ for reducible semigroups across arbitrarily large excess $e - t$: for every $r \ge 3$, the infinite family $S_r = \langle 2r, \dots, 3r-1, 3r+1, \dots, 4r-1\rangle$ has $e(S_r) = 2r - 1$, $t(S_r) = r$, $g_F(S_r) = 3r$, and $e(S_r) - t(S_r) = r - 1$, yet attains $\Delta_{2r}(S_r) = 2$. In particular, $S_4 = \langle 8, 9, 10, 11, 13, 14, 15\rangle$ ($e = 7, t = 4, \Delta_8 = 2 < 3$) refutes $\Delta_{a_k}(a) \ge \min(3, e - t)$ for reducible semigroups.
3. **Explicit Positive Syzygy-Box Realizations & Simultaneous Rank-0 Extinction (Theorem 4.1):** Explicit positive syzygy-box realizations on $O_e = \langle e, \dots, 2e-1\rangle$ (contiguous block of $e - 1 = a_0 - 1$ ceiling holes) and $S_r$ (centrally punctured symmetric block of $2r - 2 = a_0 - 2$ ceiling holes), with simultaneous rank-0 Cauchy-Lorentz extinction on all ceiling holes and exact full $\mathbb{Q}$-rank on all surviving palindromic weights.

## Contents

- `gendroprigid_1.0.2.pdf` — Compiled manuscript PDF.
- `main.tex` — Complete LaTeX manuscript source.
- `fig_gendroprigid.pdf` — Two-panel vector figure.
- `verify_gendroprigid.py` — Standalone Python 3 exact rational verifier (`fractions.Fraction` and `sys` only; zero floating-point arithmetic; zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 integrity manifest for the packaged files.

## Reproducibility & Verification

```bash
python3 -I -S -B verify_gendroprigid.py
python3 -I -S -B -O verify_gendroprigid.py
python3 -I -S -B verify_gendroprigid.py --negative   # expected exit code 2
```

## Acknowledgments & Disclosure

The author thanks the authors of the works cited here, whose results this paper builds on. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Previous public version (1.0.1): https://doi.org/10.5281/zenodo.25511138
Version 1.0.0: https://doi.org/10.5281/zenodo.25457758
Concept record: https://doi.org/10.5281/zenodo.25457757

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25546716
