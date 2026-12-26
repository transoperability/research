# Multistationarity with real-analytic rates: a counterexample to Kaufman and Soulé's conjecture and an unconditional edge-sense dichotomy

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea · ORCID 0009-0007-6512-3326 · https://www.transoperability.com/ · https://www.transoperability.org/

- `paper/main.pdf` — the paper (version `1.0.3`).
- `paper/main.tex` — LaTeX source.
- `verification/verify_ks_dichotomy.py` — exact integer/`Fraction` verification of the Cauchy–Binet engine (Theorem 1), the three-species strictly positive rational counterexample to the intended hooping-sign reading (Theorem 2), and the cautionary polynomial example under the sign-labelling rule (Proposition 1, with reactions `r1: Z->X`, `r2: X->Z`, `r3: Z->Y`, `r4: Y->Z` and determinants `-2` at `(1,1,3)` and `+2` at `(3,1,1)`). Supports `--mutate` negative controls (`M1_CB_MISMATCH`, `M2_SHIFT_TOO_SMALL`, `M3_BREAK_CR`, `M4_POLY_DET_FLIP`) and rejects unknown CLI arguments with exit code `2`.
- `verification/verify_ks_condition_c.py` — exact verification of Condition (C) on all 66 signed Jacobian products (528/528 pairs for Theorem 2, 306/306 pairs for Proposition 1), the five-parameter open rational family with parallelogram-SOS positivity (Condition (C) verified on the base instance `(2,1,2,10,10)` only), the linear-decay sign-flip check (Theorem 3), and the non-unimodular rank-3 Cauchy–Binet example. Supports `--mutate` negative controls (`M1_WITNESS_FAIL`, `M2_NONPOS_SPEC`) and rejects unknown CLI arguments with exit code `2`.
- `lean/KsDichotomyFiniteAlgebra.lean` — zero-import pure `Init` Lean 4 file checking the finite algebraic sign-collapse lemmas (does not formalize the analytic steps of Theorem 1).

## Changes from Version 1.0.2

1. Defined contributing-reaction RLIG edge presence, sign, and admissible hoopings in Section 2 and corrected "edge-sense strengthening" to "edge-sense variant" (and "stronger" to "weaker" in Section 1).
2. Restricted Theorem 1 Step 4 to `det A_{I,J} != 0` groups and stated pair cancellation of non-injective `j` terms.
3. Added complete 2-hooping enumeration and explicit `v_x(1,2)=1/4 > 0 > -2/25=v_x(3,2)` sign change to Theorem 2.
4. Completed the triangle-inequality, division, and strictness steps deriving `|w| < C` for the five-parameter family.
5. Updated legacy Theorem 3/4 labels in both verification scripts to Proposition 1 / Theorem 3, removed obsolete `Conj1 FAILS` stdout text, and added strict CLI argument rejection (exit code `2`) to `verification/verify_ks_dichotomy.py`.
6. Removed the contradictory "Preprint (version DOI pending assignment)" line from page 1 and removed internal keywords from `pdfkeywords`.
7. Refined Condition (C) empty-product and nondegeneracy wording, stated disjoint occurrence regions in Proposition 1(3), scoped "unconditional" in Abstract (2), and documented what the verification scripts do not check.

## Changes from Version 1.0.1

Following independent post-release review:
1. Demoted the former Theorem 3 to a cautionary proposition (Proposition 1) clarifying that the sign-labelling rule makes edge-sense variability vacuous by construction and is not the rule used in Kaufman and Soulé (2019), Example 4 and Sections 7.2–7.3.
2. Removed the misattribution of an "individual-rate RLIG" to Sections 7.2–7.3 and reframed Theorem 2 as a counterexample to the intended hooping-sign reading closing the real-analytic case left open by Correia (2026), and Theorem 1 as an unconditional edge-sense strengthening.
3. Repaired Step 4 of Theorem 1 with the `(I, J)`-grouping and common nonvanishing-locus density argument, citing the sign formula at the end of Section 7.3.
4. Corrected the printed positivity certificate of Theorem 2 to `100 D^2 - (n_r^2 + n_i^2) = 16(x - y)^2 + R(x, y)` matching the verifier.
5. Updated the strictly monotonic citation to Wiuf and Feliu (2013) and Feliu and Wiuf (2015), corrected "reduced Jacobian" to "full Jacobian" in the 33-product count, clarified nondegeneracy and compatibility-class hypotheses, and narrowed claims for the five-parameter family and Theorem 3.
6. Added `--mutate` negative controls and strict CLI argument rejection to `verification/verify_ks_condition_c.py`, listed explicit witness points and the `u_x` point-value table in the paper, and cleaned PDF metadata keywords.

## Replay

Run from the archive root using standard-library Python 3:

- `python3 -I -S -B -W error verification/verify_ks_dichotomy.py`
- `python3 -I -S -B -O -W error verification/verify_ks_dichotomy.py`
- `python3 -I -S -B -W error verification/verify_ks_condition_c.py`
- `python3 -I -S -B -O -W error verification/verify_ks_condition_c.py`

Concept DOI: https://doi.org/10.5281/zenodo.25548613
Previous version (1.0.2): https://doi.org/10.5281/zenodo.25618211

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627358
