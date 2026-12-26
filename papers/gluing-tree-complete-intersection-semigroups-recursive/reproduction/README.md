# Gluing-Tree Complete-Intersection Semigroups, Recursive Asymmetric Box-Cap Frobenius Windows, and Tree-Guided Cut-Cone Realizability

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0 | **DOI:** `10.5281/zenodo.25446691` | **License:** CC-BY-4.0

## Overview

This package contains the manuscript, LaTeX source, vector figure, citation metadata, and standalone exact rational/integer verifier for arbitrary Delorme gluing-tree complete-intersection numerical semigroups under asymmetric coordinate box caps:

1. **Recursive Gluing-Tree Box-Cap Sufficiency (Theorem 2.1):** Exact compositional window-width law ($W_A \ge k_2$, $W_B \ge k_1 \implies I_V(C) \subseteq \mathcal{S}_V(C)$ with $W_C = k_1(W_A + 1) + k_2(W_B + 1) - 2k_1k_2 - 1$) and an $O(s)$ top-down recursive CRT solver valid for every complete-intersection numerical semigroup, including balanced $s = 4$ gluings whose leave-one-out GCDs are all $1$.
2. **Exact Leaf-Branch Drop Missing-Set Characterization (Theorem 2.2):** At any leaf-gluing node $C = (k_1 A, k_2 \cdot 1)$ with $W_A \ge k_2$, setting $V_{\mathrm{leaf}} = k_1 - 1$ yields $I_V(C) \setminus \mathcal{S}_V(C) = \{n \in I_V(C) : k_1 \mid n\}$ identically.
3. **Tree-Guided Cut-Cone Realizability & Leaf-Cap Chamber Extinction (Theorems 3.1 & 3.2):** Full-rank $(r + s) \times (r + s)$ quadratic cut-variance orbit matrices ($\det M \ne 0$) for non-CRT $s = 3$ and balanced $s = 4$ profiles, plus sharp single-unit leaf-cap chamber extinction and revival.

## Contents

- `gluetree_frob_boundary_1.0.0.pdf` — Compiled manuscript PDF
- `main.tex` — LaTeX source
- `fig_gluetree_frob.pdf` — Two-panel vector figure
- `verify_gluetree_frob.py` — Standalone zero-float, zero-assert exact verifier (`fractions`, `sys` only)
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — SHA-256 checksums for all release files

## Exact Verification

Run in both standard and optimized modes, plus negative sentinel check (expected exit code 2):

```bash
python3 -I -S -B verify_gluetree_frob.py
python3 -I -S -B -O verify_gluetree_frob.py
python3 -I -S -B verify_gluetree_frob.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25446691
