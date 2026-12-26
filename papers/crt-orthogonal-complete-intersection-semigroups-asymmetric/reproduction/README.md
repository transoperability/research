# CRT-Orthogonal Complete-Intersection Semigroups, Asymmetric Box-Cap Frobenius Windows, and Coordinate-Selective Chamber Extinction on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.4 | **Concept DOI (all versions):** `10.5281/zenodo.25446146` | **Previous version (1.0.3):** `10.5281/zenodo.25615265` | **Earlier versions:** 1.0.2 (`10.5281/zenodo.25546571`), 1.0.1 (`10.5281/zenodo.25510603`), 1.0.0 (`10.5281/zenodo.25446147`) | **License:** CC-BY-4.0

## Overview

This package contains the manuscript, LaTeX source, vector figure, citation metadata, and standalone exact rational/integer verifier for arbitrary-dimension ($s \ge 2$) CRT-orthogonal complete-intersection semigroups under asymmetric coordinate box caps $V = (V_1, \dots, V_s)$ with $V_j \ge d_j$ or $V_j = d_j - 1$ (the range $V_j \le d_j - 2$ remains open):

1. **CRT-Orthogonal Master Theorem & Asymmetric Box-Cap Sufficiency (Theorem 2.1):** Exact positive Frobenius threshold $g_+(a) = (s - 1)D$ and zero-hole filling of the palindromic window $I_V(a)$ for every asymmetric box $V \ge d$, with an $O(s)$ constructive CRT solver.
2. **Exact Multi-Coordinate Drop Missing-Set Characterization (Theorem 2.2 & Corollary 2.3):** Exact divisibility-union missing set $I_V(a) \setminus \mathcal{S}_V(a) = \{n \in I_V(a) : \exists\, j \in J,\, d_j \mid n\}$, exact inclusion-exclusion hole count, and uniform-cap critical jump $H_a(d_1 - 1) = \max(0, \sum_{j=2}^s a_j - (2s - 3)a_1 - 1)$ with $V_{\mathrm{perm}}(a) = d_1$ whenever $\sum_{j=2}^s a_j \ge (2s - 3)a_1 + 2$.
3. **Universal Leave-One-Out GCD Lower Bound (Theorem 3.1):** Lower bound $V_{\mathrm{perm}}(a) \ge \max_j \gcd(\{a_i : i \ne j\})$ for arbitrary coprime tuples, illustrated on six non-CRT-orthogonal triples (each is a complete intersection by gluing) and two non-complete-intersection strict-excess triples $(4, 15, 25)$ and $(5, 18, 24)$.
4. **Asymmetric Cut-Cone Lifting & Coordinate-Selective Chamber Extinction (Theorem 4.1):** Constructive CRT feasibility of $\sum_j q_j v_j = Q$ under $V \ge d$ and single-unit drops $V_j = d_j - 1$, with full-rank $(r + s) \times (r + s)$ quadratic cut-variance orbit matrices ($\det M \ne 0$) certified via exact Bareiss determinants on the tested $s = 3$ (six) and $s = 4$ (four) witness chambers, plus coordinate-selective chamber extinction and revival.

## Contents

- `crtbox_frob_boundary_1.0.4.pdf` — Compiled manuscript PDF
- `main.tex` — LaTeX source
- `fig_crtbox_frob.pdf` — Two-panel vector figure
- `verify_crtbox_frob.py` — Standalone zero-float, zero-assert exact verifier (`fractions`, `sys` only)
- `CITATION.cff` — Citation metadata
- `CHANGELOG.md` — Version history
- `RUN_RECORD.md` — Verification and build record
- `SHA256SUMS.txt` — SHA-256 checksums for all release files

## Exact Verification

Run in both standard and optimized modes, plus negative sentinel check (expected exit code 2):

```bash
python3 -I -S -B -W error verify_crtbox_frob.py
python3 -I -S -B -O -W error verify_crtbox_frob.py
python3 -I -S -B -W error verify_crtbox_frob.py --negative
sha256sum -c SHA256SUMS.txt
```

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25446146
Previous version (1.0.3): https://doi.org/10.5281/zenodo.25615265
Version 1.0.2: https://doi.org/10.5281/zenodo.25546571
Version 1.0.1: https://doi.org/10.5281/zenodo.25510603
Version 1.0.0: https://doi.org/10.5281/zenodo.25446147

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650131
