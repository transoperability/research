# Verification Run Record

- **Date (UTC)**: 2026-12-24
- **Python**: Python 3.11.2 (stdlib only: `fractions`, `math`, `itertools`, `ast`, `hashlib`, `sys`)
- **LaTeX**: `pdflatex` (3 passes, 0 warnings, 0 overfull/underfull `\hbox`, 6 pages A4)
- **Novelty Status**: `UNVERIFIED-NOVELTY` (certified consistency re-check only)

## Dual-Mode Execution Results

1. `check_independent_multiphase_tides.py`
   - `python3 -I -B check_independent_multiphase_tides.py` -> exit `0`, `RESULT PASS 9/9` (`G1`--`G8` exact symbolic/rational; `G9` float illustration `min Re(mu J) = 1.002858 >= 1`).
   - `python3 -I -B -O check_independent_multiphase_tides.py` -> exit `0`, `DIFF=0` vs normal mode.
   - Mutation controls `--mutate 1` through `--mutate 6` -> all 6 exit `1` (`RESULT FAIL 8/9`).
   - Reciprocity blind-spot audit on the 8x8 matrix of Eqs. (A1), (A3)--(A7): `J(A + I/r)` symmetry catches single-monomial sign flips in `55/79` off-diagonal monomials; `24/79` monomials in the 8 conjugate-pair entries `(0,2),(2,0),(1,3),(3,1),(4,5),(5,4),(6,7),(7,6)` map to the diagonal of `J(A + I/r)` and are unconstrained by symmetry.

2. `verify_primary_multiphase_tides.py`
   - `python3 -I -B verify_primary_multiphase_tides.py` -> exit `0`, `VERDICT: PASS (8/8 gates passed)`.
   - `python3 -I -B -O verify_primary_multiphase_tides.py` -> exit `0`, `DIFF=0` vs normal mode.
   - Negative / mutation controls: `--negative` -> exit `1` (`C06` FAIL, `7/8`); `--mutate 1` -> exit `1` (`C01` FAIL, `7/8`).
   - **Disclosure**: Gate `C07_PROVENANCE_AND_SCOPE_GUARDS` checks a static metadata dictionary and always passes.

3. `verify_secondary_multiphase_tides.py`
   - `python3 -I -B verify_secondary_multiphase_tides.py` -> exit `0`, `OVERALL PASS 16/16`.
   - `python3 -I -B -O verify_secondary_multiphase_tides.py` -> exit `0`, `DIFF=0` vs normal mode.
   - Negative / mutation controls: `--negative` -> exit `1` (`G14` FAIL, `15/16`); `--mutate 1..4` -> all 4 exit `1` (`G02`, `G04`, `G07`, `G10` FAIL respectively, `15/16`).
   - **Disclosure**: Gate `G16_MUTATE_ID_STRICT_GUARD` checks CLI argument validity and always passes on nominal runs.

## Omitted Artifacts

- An exploratory Lean 4 file of polynomial identities from earlier working notes was omitted from this package because two sub-lemmas checked weaker/single-point statements, its witness block contained arithmetic tautologies, and Lean 4 is not installed in the release build environment to re-verify an edited file.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25615417
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
