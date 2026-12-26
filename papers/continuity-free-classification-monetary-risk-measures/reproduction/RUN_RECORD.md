# Run Record

Date: 2026-12-26
Version: 1.0.4 (post-release review revision of v1.0.3 `10.5281/zenodo.25628579`; Concept DOI `10.5281/zenodo.25586914`)

## Deterministic Verification Record (v1.0.4)

- Paper PDF (v1.0.4 candidate build): `paper/main.pdf` (10 pages A4, 434,808 bytes, SHA-256 `4cdeaab9da881aa21e7fe12f9694887ed5e0f21587e05191b9f8ee2dac2c5213`; `pdflatex` 3 passes, 0 errors, 0 warnings, 0 overfull boxes, `pdftotext -bbox` max `xMax=533.63` on width `595.28`, 0 overflows)
- Paper PDF (deposited v1.0.3): 137,261 bytes, SHA-256 `0334aeb5e81e679d8ff7a063693a3cc71dd132a9583bae52744eb58440d04fcb`, typeset with Tectonic (historical v1.0.3 candidate `pdflatex` build: 10 pages A4, 435,255 bytes, SHA-256 `5c2369cb3ebbe8dac2a80033a9f08d8a7c4a88c864034d4006385708a4015de2`).
- Author header on p. 1: `Henry Chan Jung`, `B2AGI · TRANSOPERABILITY`, both `https://www.transoperability.com/` and `https://www.transoperability.org/`, single `ORCID 0009-0007-6512-3326`, `December 26, 2026 · Version 1.0.4`
- `pdfinfo`: `Author: Henry Chan Jung`; `Keywords: monetary risk measures, ambiguity-averse MDP, robust MDP, stationary optimality, translation invariance, non-rectangular uncertainty set, exact rational verification`
- `scripts/check_independent_epistemic_mdp.py` (`-I -B` vs `-I -B -O`): `DIFF=0`, `ALL PASS checks=74 mutate=0`, stdout SHA-256 `84771639fc254d0edbc10d9f78224572e3b7703a7c6b03faee5575dacaecc3ba`; `--mutate 1..3`: 3/3 exit `1` (`A_s2_unique_beta0`, `C_solution_min`, `D_value_1`)
- `scripts/verify_jordan_2612_31397.py` (`-I -B` vs `-I -B -O`) and `scripts/verify_jordan_2612_31397.c` (`gcc -std=c99 -O2 -Wall -Wextra -Werror`, 0 warnings): bit-identical `SUMMARY|TOTAL=56|FNV1A_64=b5e0ff4594a3d6ea`, stdout SHA-256 `9ec72d32b313e1968c2db48d599a8853dcbf413626cea7361742488a82601abd`; `--negative 1..3`: 3/3 exit `1` (`S1_MAXIT_c1_1`, `S2_MDP_MIX_c1_1`, `S4_FE_REJECT_QUAD`); C `--negative 1`: exit `1`. Limitations disclosed in manuscript Section 6 (`non_srec_ok` / `non_cw_ok` placeholders, `S3_FRONTIER_DOM` narrow scope, 11–13-point grid uniqueness checks).
- Lean file (`lean/jordan_2612_31397_epis_mdp_stationary_risk.lean`): unchanged from v1.0.3; integer arithmetic of `max(a, b - c)` and concrete example values only (`thm15`, `thm16` trivial; no risk measures, probability spaces, or MDPs); not re-compiled because Lean 4 CLI is unavailable in this environment.

## Revision Summary (v1.0.3 -> v1.0.4)

- Must-Fix 1: Removed organizational labels from `main.tex` `pdfkeywords`, added `https://www.transoperability.org/` to the page-1 header alongside `.com`, removed the own-version DOI line from page 1 (updating previous-version pointer to v1.0.3 `10.5281/zenodo.25628579`), and separated deposited v1.0.3 PDF facts from historical and v1.0.4 candidate builds in `RUN_RECORD.md`.
- Must-Fix 2: Explicitly defined `$b := \min_i \essinf X_i$`, `$a+b := \max_i \esssup X_i$`, and handled the trivial `$a = 0$` case in Theorem 1 `(3) => (4)`.
- Recommended 1: Separated Concept DOI and previous-version archive links cleanly in `README.md`.
- Recommended 2: Added explicit machine slope-sign checks (`A_s1_slope`, `A_s2_slope`) in `scripts/check_independent_epistemic_mdp.py` (`checks=64` -> `checks=74`).

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25641199
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
