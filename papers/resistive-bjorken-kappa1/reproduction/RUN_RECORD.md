# RUN_RECORD — resistive-bjorken-kappa1 v1.0.1

- **Version**: 1.0.1 (2026-12-24)
- **Concept DOI**: `10.5281/zenodo.25580241`
- **Previous version**: v1.0.0 (`10.5281/zenodo.25580242`)
- **Author**: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326

## Verification Summary (2026-12-24)
1. `python3 -I -S -B -W error verification/verify_resistive_bjorken_a.py`:
   - `AST_VIOLATIONS=0`, `GATES_PASSED=16/16`, `OVERALL_STATUS: PASS`, exit 0
2. `python3 -I -S -B -W error verification/verify_resistive_bjorken_b.py`:
   - `ast_hits=0`, `SUMMARY: 8/8 ALL_PASS`, exit 0
   - `CANONICAL_DIGEST: d619d0a7679ae07a61a9faf35b7823d96bd87a638c4b2a57f24cee3732955ab7`
3. `python3 -I -S -B -W error verification/check_independent_resistive_bjorken.py`:
   - `ALL CHECKS PASS`, exit 0
4. C replay `gcc -std=c99 -O2 -Wall -Wextra -Werror verification/replay_resistive_bjorken.c -o /tmp/replay_bjorken && /tmp/replay_bjorken`:
   - Updated G check to `G = sqrt(1 + W^2 u^2) = 5/4` at `W = 3/4, u = 1`, `-G * B = -705/128`
   - `C_REPLAY_G_AT_3_4 G=5/4 minus_GB=-705/128`, `OVERALL=PASS`, exit 0
5. Exact spot-checks:
   - `B(W, u=1, s=+1)` vanishes at `W = -4.401201` (`B = -3.55e-15`); `B(3/4, 1, 1) = 141/32`
   - `C_m = (-1)^{m-1}/m * (m!/(2m-1)!)^2` verified for `m = 1..6`
6. `pdflatex` (2 passes on `paper/main.tex`, using `graphicx` in place of unavailable `adjustbox`):
   - `main.pdf`: 5 pages, 335,913 bytes, zero errors, zero warnings, zero undefined references.
7. Lean formalization: `proof_files/ResistiveBjorken.lean` preserved unchanged (integer/polynomial identities only; no Lean compiler installed in this environment).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25615049
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
