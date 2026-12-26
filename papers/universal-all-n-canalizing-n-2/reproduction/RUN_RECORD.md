# Run Record — Version 1.0.5 (December 24, 2026)

- Build environment: Python 3 stdlib only (`pdflatex` 3-pass); Lean 4 toolchain **not installed** in this packaging environment.
- `AllNCanalizingObservabilityAddendum.lean`: 993 lines, SHA-256 `833fb40c07cc36591461077ef284756ae9ea045580f5abfb68d99491dfc74b14` (static audit: 16/16 `halias` call sites pass explicit `p ≠ q` proof terms; **re-compilation pending in a Lean 4 environment**).
- `verify_all_n_canalizing_observability_addendum.py`: 457 lines, SHA-256 `c519189a46628613ded2b41f8441fce91ee82402a20c36d623715db4b20789ef` (AST: 0 floats, 0 true divisions, 0 asserts).
- Concept DOI: `https://doi.org/10.5281/zenodo.25406484`
- Previous public version DOI: `https://doi.org/10.5281/zenodo.25557035`

## Dual-Mode Python Replay
- `python3 -I -B verify_all_n_canalizing_observability_addendum.py` (rc=0) vs `-O` (rc=0): `DUAL_MODE_DIFF_BYTES=0`
  - `CHECK1_Q5_SUBFAMILY_UNCONN_ALIASED=291 CONN_ALIASED=0` (restricted subfamily; 341,022/816/0 external counts are reported, not replayed)
  - `CHECK2_Q6_ZERO_EDGE_CUT_CONFIGS=2032`
  - `CHECK3_SHARPNESS_F5CAN_K2=10/10_K3=6/10_FMAJ4_K2=6/6_F5NONCAN_K3=10/10`
  - `CHECK3_FMAJ4_NONTRIV_TRAPS=0_CYCLES_VERIFIED=2/2`
  - `ALL_CHECKS_PASS=TRUE`
- `--negative`: rc=1, `NEGATIVE_CONTROLS_ALL_CAUGHT=3/3`
- `--bogus`: rc=2

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25613391
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
