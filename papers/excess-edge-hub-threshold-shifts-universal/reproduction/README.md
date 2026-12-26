# Excess-Edge Hub-Threshold Shifts and Universal Bilateral Local-Star Immunity in Arbitrary Join Clusters H_k + B_r under avg-EQ

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)
- **Version:** `1.0.1` (December 21, 2026; revises v1.0.0, DOI `10.5281/zenodo.25466107`; Concept DOI `10.5281/zenodo.24763403`)
- **License:** CC BY 4.0

## What changed in 1.0.1

Following post-release review of version 1.0.0:
1. Corrected the heavy-rim slope in Theorem 2, eq. (5), the abstract, Table 1, and the proof of Theorem 2 from `sigma_rim` to `sigma'_rim(v_0) = (k-2)(r-d_B-1) + (Sigma_B(v_0) - d_B - 2t_B(v_0)) >= 0`.
2. Updated the range wording in the proof of Theorem 1(2) to `k >= 4`.
3. Updated `verification/verify_general_rim_avg_eq.py` to check the exact linear expansion in `p_v` directly.
4. Standardized author initials in bibliography entry `[1]` to `H. C. Jung`.

All other theorems, identities, tables, and checks remain unchanged.

## Contents

- `paper/main.pdf` — Compiled manuscript
- `paper/main.tex` — LaTeX source
- `verification/verify_general_rim_avg_eq.py` — Pure integer / `fractions.Fraction` verifier
- `CITATION.cff` — Citation metadata
- `README.md` — Archive description
- `SHA256SUMS` — SHA-256 checksums for all files

## Reproduction

```bash
shasum -a 256 -c SHA256SUMS
python3 -I -S -B verification/verify_general_rim_avg_eq.py
python3 -I -B -O verification/verify_general_rim_avg_eq.py
```

Both invocations produce identical output ending with:
`GRID_CHECKS=9463 INSTANCE_CHECKS=4 NEG_CONTROLS=2 STATUS=PASS_ALL`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25490472
