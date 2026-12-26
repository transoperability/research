# Structural Parameter Trichotomy and Sharp Thresholds for the Price of Stability in Simple Symmetric Fractional Hedonic Games (Version 1.1.1)

- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · www.b2agi.com · www.transoperability.com · www.transoperability.org · ORCID 0009-0007-6512-3326
- **Concept DOI:** `10.5281/zenodo.25555399`
- **Previous version DOI:** `10.5281/zenodo.25617015` (Version 1.1.0); `10.5281/zenodo.25555400` (Version 1.0.0)
- **Date:** 25 December 2026
- **Primary Reference:** T. Hanaka, A. Ikeyama, and H. Ono, *Tight Bounds for the Price of Stability of Simple Symmetric Fractional Hedonic Games*, `arXiv:2612.33066v2` (December 22, 2026).

## Verification

```bash
cd verification
python3 -I -B verify_fhg_pos_bounds.py
python3 -O -I -B verify_fhg_pos_bounds.py
gcc -std=c99 -O2 -o verify_fhg_pos_bounds_c verify_fhg_pos_bounds.c && ./verify_fhg_pos_bounds_c
python3 -I -B check_independent_pos_bounds.py
# Lean 4 (requires lean binary; core-only, no Mathlib):
lean -DwarningAsError=true FhgPosBounds.lean
```

Expected digest for `verify_fhg_pos_bounds.py` (standard, `-O`, and C99 byte-identical): `TOTAL_FNV1A_64=0a33e52a82570b98`, `ALL_6_SUITES_PASS`.
`check_independent_pos_bounds.py` ends with `ALL CHECKS PASS`.
`FhgPosBounds.lean` checks core arithmetic inequalities only (no Mathlib, no `sorry`; graphs and Nash stability are proved by hand). Retained v1.0.0 Lean files `SharpThresholds.lean` (`thm12_Hprime_fvs3_scaling`, `fvs(H'_k) <= 3`) and `StructuralPoS.lean` (`fvs(G'_k) <= 4`) certify the bounds for `H'_k` and `G'_k`; the `fvs = 2` result applies to the 2-tree families (`thm:2tree_740` and Hanaka–Ikeyama–Ono Theorem 3.2).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627327
