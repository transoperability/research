# Run Record — list-estimation-constant-1.0.0

Date: 2026-12-25
Version: 1.0.0 — Preprint.

## Verifier Replays

1. `python3 -I -S -B -W error check_independent_listest2.py`
   - Exit status: `0`
   - Summary: `SUMMARY pass=24 total=24`
   - All `[CERT]` lines are byte-identical to `check_independent_listest2.out`. Small floating-point rounding differences (~1e-15) occur only in the `[NUM]` asymmetric centroid iteration diagnostics.

2. `python3 -I -B verify_list_estimation_constants.py` and `-I -B -O`
   - Exit status: `0` (byte-identical between standard and `-O` runs)
   - Summary: `SUMMARY|PASS_ALL|60/60|FNV1A_64=0873d46bc50e3055|MUT=NONE`

3. `cc -O2 -std=c99 -Wall -Wextra -Werror -o /tmp/vlec_c verify_list_estimation_constants.c -lm && /tmp/vlec_c`
   - Zero warnings, exit status: `0`
   - Byte-identical to `verify_list_estimation_constants.py`.

4. `list_estimation_constants.lean`
   - The `lean` binary is not installed in the build environment used for this package; the Lean 4 file is carried forward verbatim without re-execution.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25626430
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
