# Run Record — Version 1.0.3

- Date: 25 December 2026
- Package: `kaufman-soule-real-analytic-1.0.3`
- Concept DOI: `10.5281/zenodo.25548613`
- Previous version: `1.0.2` (`10.5281/zenodo.25618211`)
- LaTeX build: 2-pass `pdflatex` on `paper/main.tex` (11 pages, 396,902 bytes, zero `Overfull \hbox`, build artifacts `.aux`/`.log`/`.out` removed prior to checksumming and packaging).
- Python verification (stdlib only, exact `int`/`Fraction`, zero `float` literals, zero `assert` statements, strict dual-mode `-I -B` vs `-O -I -S -B -W error`, byte-identical stdout):
  - `verification/verify_ks_dichotomy.py`: `KS_DICHOTOMY_VERIFY_PASS`, stdout SHA-256 `609e69c4996df10e30e45f5dfc08557b819cebd4eae609eef67e929d03ccb076`, 4/4 mutations (`M1_CB_MISMATCH`, `M2_SHIFT_TOO_SMALL`, `M3_BREAK_CR`, `M4_POLY_DET_FLIP`) exit `2`, `--mutate BOGUS` and `--bogus` exit `2`.
  - `verification/verify_ks_condition_c.py`: `KS_CONDITION_C_FAMILY_PASS`, stdout SHA-256 `d01106b82ebffcd90a94c6aa8f4f718603ba58a4bbe987024cedc5ff840f29f8`, 2/2 mutations (`M1_WITNESS_FAIL`, `M2_NONPOS_SPEC`) exit `2`, `--mutate BOGUS` and `--bogus` exit `2`.
- Lean 4: `lean/KsDichotomyFiniteAlgebra.lean` preserved unchanged from Version 1.0.1 (zero imports, pure `Init`; `lean` binary absent in the build environment, so kernel replay was not run).

## Revision 1.0.3
- Defined contributing-reaction RLIG edge presence, sign, and admissible hoopings in Section 2 and replaced "edge-sense strengthening" with "edge-sense variant" (and "stronger" with "weaker" in Section 1).
- Restricted Theorem 1 Step 4 common-sign argument to `det A_{I,J} != 0` groups and stated pair cancellation of non-injective `j` terms.
- Added complete 2-hooping enumeration and explicit `v_x(1,2)=1/4 > 0 > -2/25=v_x(3,2)` sign change to Theorem 2.
- Added triangle-inequality, division, and strictness steps deriving `|w| < C` for the five-parameter family.
- Updated legacy Theorem 3/4 labels in both verification scripts to Proposition 1 / Theorem 3, removed obsolete `Conj1 FAILS` stdout text, and added strict CLI flag rejection (exit `2`) to `verify_ks_dichotomy.py`.
- Removed the contradictory "Preprint (version DOI pending assignment)" line from page 1 and removed internal keywords (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`) from `pdfkeywords`.
- Refined Condition (C) empty-product and nondegeneracy wording, stated disjoint occurrence regions in Proposition 1(3), scoped "unconditional" in Abstract (2), and documented what the verification scripts do not check.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25627358
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
