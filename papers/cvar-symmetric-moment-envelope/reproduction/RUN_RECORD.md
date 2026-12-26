# RUN_RECORD (`1.0.0`, `EXTERNAL_RELEASE: candidate at submission (released as 1.0.0)`)

- **Target ID**: `SELF-24961794-H2`
- **Baseline**: `SELF-24961794` (`1.0.1-rc1`, Concept DOI `10.5281/zenodo.24961794`)
- **Date**: 2026-12-15
- **AST Gate (`verification/verify_release.py`)**: `divs=0 floats=0 asserts=0 eval_exec=0`
- **Dual-Mode Replay**:
  - `python3 -I -B verification/verify_release.py` -> `RELEASE_REPLAY_PASS sym_upper=7 sym_lower=7 pos_ctrl=10 neg_ctrl=3`
  - `python3 -I -B -O verification/verify_release.py` -> `RELEASE_REPLAY_PASS sym_upper=7 sym_lower=7 pos_ctrl=10 neg_ctrl=3`
  - `DUAL_MODE_DIFF=0`
- **LaTeX Build**: 3-pass `pdflatex` (`CLEAN_LOG`, `0` overfulls, `0` warnings, 4 pages visually inspected at 150 DPI).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25290557
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
