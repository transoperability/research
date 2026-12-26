# Complete Static Arcs, Finite Stellar Records, and Two-Redshift Rigidity in Spherical Gravitational Lensing

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.3 (December 2026)
- **Concept DOI:** `10.5281/zenodo.25528016`
- **Previous version:** `10.5281/zenodo.25614292` (v1.0.2)
- **License:** CC-BY-4.0

## Overview

This archive reproduces all exact rational identities, conic reductions, second-plane Bernstein design determinants, Eddington positivity margins, and negative controls in the paper:

1. Exact three-image Plummer triples on two distinct source planes (`K = 85/56`, `w_1 = 1`, `w_2 = 2275/1972`, `k_2 = 1625/928`) and plane-1 sign separation of the second-plane outer pair.
2. Pair-conic irreducibility identity and 735 exact odd/even univariate conic reductions (`deg_Y H_k <= d - 1`).
3. Exact 11x11 second-plane Bernstein design determinant `det(M_11) = 28422 != 0 (mod 65537)` at `Y_j = -j/16` (`j = 1, ..., 11`).
4. Exact conditional Eddington positivity margin for `nu(u) = (1 - u)_+^7` and 3/3 negative controls (plus `--negative` CLI failure-mode check exiting with status `2` and strict rejection of unrecognized CLI flags with status `2`).

## Verification Instructions

```bash
python3 -I -S -B -W error verification/verify_resolved_arc_spt.py
python3 -O -I -S -B -W error verification/verify_resolved_arc_spt.py
python3 -I -S -B -W error verification/verify_resolved_arc_spt.py --negative   # exits with status 2
python3 -I -S -B -W error verification/verify_resolved_arc_spt.py --bogus      # exits with status 2
sha256sum -c SHA256SUMS.txt
```

Concept DOI: https://doi.org/10.5281/zenodo.25528016

Previous version (1.0.2): https://doi.org/10.5281/zenodo.25614292

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650034
