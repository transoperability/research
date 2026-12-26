# Changelog

## Version 1.0.1 (revision after post-release review of v1.0.0)

Concept DOI: `10.5281/zenodo.25537645`
Previous version (v1.0.0): `10.5281/zenodo.25537646`

All changes respond to post-release review of v1.0.0:

1. **Scope narrowing (`verify_h146.py`, Abstract, Theorem 1 & proof, Table 2 row 2)**: Narrowed claims to match the exact coverage of `verify_h146.py` (`m=6` full window `[8,16]` plus the 43 pre-jump and reset windows, 87 orders total, at endpoints/midpoint and sampled `c`). Explicitly noted that orders between jumps, full window interiors, and maximality of `k*(m)` are not certified by this script. Updated the script docstring and check-2 print label accordingly; check logic is unchanged.
2. **Decay-step comparison fix (Remark 1)**: Corrected the fourth/fifth decay step comparison for the three earlier period-121 blocks (fourth steps `-2, -3, -2`, i.e., `8->6, 9->6, 9->7`, vs. `-3` at `o=42`; fifth steps `-3, -4, -4`, i.e., `6->3, 6->2, 7->3`).
3. **Corollary 1 replaced by Remark 1 (and Abstract/Open Question 1 updated)**: Removed the unproved trough-threshold corollary claim (`L_res(44)=5` triggering period 145) and replaced it with a Remark recording an exact rational spot-check at `m=979` (`k=1992`, `[2191,2193]`, `L_res(44)=3`, `D_43=24`) and `m=1004` (`k=2043`, `[2242,2255]`, `L_res(45)=14`, `D_44=25`), stating clearly that the trough-duration association is an observed pattern, not a theorem.
4. **Wording refinement**: Replaced `"all-time maximum reset width"` with `"largest reset width through o=43"` in Abstract, Introduction, and Table 1.
5. **Metadata alignment**: Updated author block URLs (`.com` and `.org`), added explicit Concept DOI and Previous version labels, and updated `CITATION.cff` to v1.0.1 with placeholder DOI pending deposit.
