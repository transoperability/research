# RUN_RECORD — Exact Bounded-Cell Discrepancy (1.0.1)

- **Build:** `pdflatex` 2-pass build → `paper/main.pdf` (**6 pages**, `493,087` bytes, exit code `0`).
- **Exact Witness Check (Python `fractions.Fraction`):**
  - `n5`: `|X|=4`, `per_line=[2, 2, 2, 2, 0]`, `max=2`
  - `n6`: `|X|=5`, `per_line=[3, 3, 3, 3, 0, 0]`, `max=3`
  - `n7`: `|X|=8`, `per_line=[0, 4, 4, 3, 3, 2, 2]`, `max=4`
- **Python (`python3 -B`):**
  - `verify_barany_2609_discrepancy_6zero.py`: `PASS`, `AST_6ZERO_AUDIT: 0/0/0/0/0/0 (extra=0)` (`case_c_exact=10`, `non_c_strict_gt=11`, `range_8_to_21=14`, `exact_6t3_family=3`, Valtr `n=5` `disc_X=4`).
  - `verify_bravo_lm10_barany_discx_half_n_6zero.py`: `ALL PASS`, `SELF_AST_AUDIT: ... total=0` (`|X|=4 disc_X=2`, `total=1242`, `tight_euler=51`, `n=5..1000`).
- **ISO C99 verifiers:** included in `verification/`; not re-compiled in this run.
- **Lean 4.35.0:** Source files included in `proof_files/` (formalizing integer-arithmetic consequences of geometric hypotheses); `lean` binary not installed in this build environment.

## Revision 1.0.1 (2026-12-24, post-release critical repair)
- Fixed M1 (CRITICAL `min` → `max` + per-line definitions `R4` + $n=5$ worked example + Case (c) inner-parallel count).
- Fixed M2 (direct proof of Valtr count `k^2`, dropped uncited Pach–Tóth attribution).
- Fixed M3 & R1 (Cone setup paragraph with exact identities `disc_X(L_1) = m + k_2 - 1`, `disc_X(L_2) = m + k_1 - 1`).
- Fixed M4 (planarity/simplicity justification for `G*` and distinct red-line intersection sentence).
- Fixed M5 (explicit `n=6, 7` witnesses printed in Theorem 2).
- Fixed M6 (demoted strictly weaker slope-1/4 theorem to Remark `rem:quarter`).
- Fixed M7 & R2 (metadata/Lean scope honesty, `liminf`/`limsup` phrasing).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25607536
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
