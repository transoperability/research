# Run record — version 1.0.4, December 25, 2026

| Step | Result | Evidence |
| --- | --- | --- |
| `python3 -I -B verification/verify_repaired_bounds_v101.py` | PASS | `REPAIRED_V101_ALL_PASS`, `REPAIRED_R0_LABEL=strict_only`, `M3_r5_v=28126`, `M3_r5_gap=782`, `L2_r5_uncond_gap=1`, `L2_r5_cond_gap=122` (stdout SHA-256 `ca4a3ea7329fd6bda0783328f92c906d18ef8ef5b78798dfbdc9a0c53393e75e`) |
| `python3 -I -B -O verification/verify_repaired_bounds_v101.py` | PASS | Byte-identical stdout to normal mode |
| `python3 -I -B verification/verify_repaired_bounds_v101.py --negative {1,2,3}` | PASS | Exit code 1 for each individual integer mode (`1`, `2`, `3`) |
| `python3 -I -B verification/verify_sign_density_gap.py` | PASS | Dual-mode Python (`-I -B` and `-I -B -O`) byte-identical: `ALL_6_SUITES_PASS`, `TOTAL_FNV1A_64=5a6ae261c10ba173` (superseded suites 5–6 do not cite) |
| `gcc -O2 -Wall -Wextra verification/verify_sign_density_gap.c` | PASS | Byte-identical stdout to Python v1.0.0 verifier |
| `python3 -I -B verification/check_independent_sign_density.py --sections A,B,C,D,E,G` | PASS | `ALL SELECTED CHECKS PASS (A,B,C,D,E,G)` (brute-force LP section `F` skipped by flag) |
| `proof_files/SignDensityGap.lean` | NOT RE-RUN | Integer arithmetic only (v1.0.0); `lean` not installed in sandbox |
| `pdflatex` (3 passes) | PASS | 11 pages Letter, 315,452 bytes, 0 errors, 0 warnings, 0 overfull hboxes, max `xMax=540.01 pt` |

## Revision notes

- Version 1.0.4 is a post-release review revision of v1.0.3 (`https://doi.org/10.5281/zenodo.25627049`), under concept DOI `https://doi.org/10.5281/zenodo.25575526`.
- Synchronized `README.md`, `RUN_RECORD.md`, and `CHANGELOG.md` to actual compiled PDF metrics (11 pages Letter, 315,452 bytes) and executable `--negative {1,2,3}` notation.
- Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` in `paper/main.tex` author block.
- Completed Sezener–Öztop (2015) bibliography entry (`Neural Computation 27(8) (2015), 1796--1823`, `doi:10.1162/neco_a_00750`).
- Added `--sections` selector and `flush=True` to `verification/check_independent_sign_density.py`.
- Removed `repository-code` field from `CITATION.cff` (`https://www.transoperability.org/` is not a code repository).
- Cleaned `pdfkeywords` in `paper/main.tex` to topical keywords only.
- Renamed `A(z)` to `A_0(z)` in Lemma `lem:split` to avoid clash with `A_j`.
- Added exact-threshold sentence after Corollary `cor:n16` explaining why `n = 15` admits no `(k >= 2, 0 <= s <= 7)` decomposition.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25639087
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
