# Apex-Density Interpolation of Naked-Core Collapse and Triangle-Sensitive Local-Star Stability in Regular-Apex Wheel Clusters under avg-EQ (v1.0.1)

- **Record**: `DOI 10.5281/zenodo.25466036` (revises v1.0.0)
- **Concept DOI**: `10.5281/zenodo.24763403`
- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID**: https://orcid.org/0009-0007-6512-3326
- **Date**: December 21, 2026

## What changed in 1.0.1

Addresses the three confirmed post-release review items on v1.0.0:
1. **Theorem 2, item 2**: Corrected the complete-apex heavy-apex gap closed form at $d=k-1$ from $(k+r-2)(k+r-1) \ge 20$ to $(k+r)(k+r-1) = m(m-1) \ge 20$, independent of $p_a$.
2. **Hand-Worked Contrast ($N=16$), $I_{5,8}$ ($d=0$)**: Corrected the apex gap line from $49(u_a(M)-u_a(C)) = 17(-4)-392 = -460 < 0$ to $20(u_a(M)-u_a(C)) = 17(-4)-160 = -228 < 0$.
3. **Hand-Worked Contrast ($N=16$), $C_5+C_3$ ($d=2$)**: Corrected the apex gap line from $72\,\Delta u_a = 17(0)-576 = -576$ to $42\,\Delta u_a = 17(6)-336 = -234$.
4. **Metadata hygiene**: Standardized the version date (`December 21, 2026`), Acknowledgments, AI-tools disclosure, and reference author initials (`H. C. Jung`).

## Verification

```bash
python3 -I -S -B verification/verify_reg_apex_wheel_avg_eq.py
python3 -I -B -O verification/verify_reg_apex_wheel_avg_eq.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25481391
