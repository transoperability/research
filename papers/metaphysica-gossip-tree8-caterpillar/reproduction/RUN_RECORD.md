# Run record — version 1.0.6, 24 December 2026

Revision note: Updated following post-release review.

| Step | Result | Last line |
| --- | --- | --- |
| `python3 -I -B verification/verify_tree8_all23.py` vs `-I -B -O` | PASS | `ALL TREE8 + CATERPILLAR VERIFICATIONS PASSED (-O IMMUNE, PURE-INTEGER): iso=23/23 cats=20/20(len=19,M2+R2,d1=13) noncats=3/3(len=20,M2+R2,d1=14,consec=0/5040,DRAT-flag-only) tampers=23/23 d2_prop=86/86 n9_caterpillars=4/4(len=22,M2+R2)` (0-byte diff) |
| `python3 -I -B verification/solve_tree8_all23.py` vs `-I -B -O` | PASS | `ENCODE_REPLAY_PASS branching_cnfs=3/3` (mode=manifest, 0-byte diff) |
| `pdflatex main.tex` (2 passes) | PASS | 0 errors, 0 warnings, 0 overfulls |

Notes:
- Companion certificate archive (`certificates/COMPANION_MANIFEST.txt`) is not bundled in this zip; `drat-trim` is not executed inside `verify_tree8_all23.py`, hence the `DRAT-flag-only` token.
- Branching-tree `opt_d2` is set to `null` in `witnesses/tree8_all23.json` (`schedule_len: 20`) pending the completeness reduction.

## Release build

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25602641
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
