# CRT-Orthogonal Complete-Intersection Semigroups, Asymmetric Box-Cap Frobenius Windows, and Coordinate-Selective Chamber Extinction on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.3 | **DOI:** Zenodo DOI pending (placeholder `10.5281/zenodo.25615265`) | **Previous public version (1.0.2):** `10.5281/zenodo.25546571` | **Version 1.0.1:** `10.5281/zenodo.25510603` | **Version 1.0.0:** `10.5281/zenodo.25446147` | **License:** CC-BY-4.0

## Overview

This package contains the manuscript, LaTeX source, vector figure, citation metadata, and standalone exact rational/integer verifier for arbitrary-dimension ($s \ge 2$) CRT-orthogonal complete-intersection semigroups under asymmetric coordinate box caps $V = (V_1, \dots, V_s)$:

1. **CRT-Orthogonal Master Theorem & Asymmetric Box-Cap Sufficiency (Theorem 2.1):** Exact positive Frobenius threshold $g_+(a) = (s - 1)D$ and zero-hole filling of the palindromic window $I_V(a)$ for every asymmetric box $V \ge d$, with an $O(s)$ constructive CRT solver.
2. **Exact Multi-Coordinate Drop Missing-Set Characterization (Theorem 2.2 & Corollary 2.3):** Exact divisibility-union missing set $I_V(a) \setminus \mathcal{S}_V(a) = \{n \in I_V(a) : \exists\, j \in J,\, d_j \mid n\}$, exact inclusion-exclusion hole count, and uniform-cap critical jump $H_a(d_1 - 1) = \max(0, \sum_{j=2}^s a_j - (2s - 3)a_1 - 1)$ with $V_{\mathrm{perm}}(a) = d_1$.
3. **Universal Leave-One-Out GCD Lower Bound (Theorem 3.1):** Lower bound $V_{\mathrm{perm}}(a) \ge \max_j \gcd(\{a_i : i \ne j\})$ for arbitrary coprime tuples, illustrated on six non-CRT-orthogonal triples (each is a complete intersection by gluing).
4. **Asymmetric Cut-Cone Lifting & Coordinate-Selective Chamber Extinction (Theorem 4.1):** Full-rank $(r + s) \times (r + s)$ quadratic cut-variance orbit matrices ($\det M \ne 0$) for $s = 3$ and $s = 4$, plus sharp single-coordinate chamber extinction and revival.

## Contents

- `crtbox_frob_boundary_1.0.3.pdf` — Compiled manuscript PDF
- `main.tex` — LaTeX source
- `fig_crtbox_frob.pdf` — Two-panel vector figure
- `verify_crtbox_frob.py` — Standalone zero-float, zero-assert exact verifier (`fractions`, `sys` only)
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — SHA-256 checksums for all release files

## Exact Verification

Run in both standard and optimized modes, plus negative sentinel check (expected exit code 2):

```bash
python3 -I -S -B verify_crtbox_frob.py
python3 -I -S -B -O verify_crtbox_frob.py
python3 -I -S -B verify_crtbox_frob.py --negative
```

Previous public version (1.0.2): https://doi.org/10.5281/zenodo.25546571
Version 1.0.1: https://doi.org/10.5281/zenodo.25510603
Version 1.0.0: https://doi.org/10.5281/zenodo.25446147

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615265
