# Run Record — unif-robust-junta-swap-1.0.1

Date: 2026-12-25
Release status: Preprint (version DOI pending assignment); Concept DOI 10.5281/zenodo.25615689; prior v1.0.0 DOI 10.5281/zenodo.25615690.

## Verifier Replays

1. `python3 -I -B verify_robust_junta.py`
   - `SUITE1_PARAM_CONTRACTIONS: 10/10`
   - `SUITE2_HYPERGEOM_EXACT: 10/10`
   - `SUITE3_CUBE_SOUNDNESS: 10/10`
   - `SUITE4_PHASE1_BIJECTION: 10/10`
   - `SUITE5_TV_LADDER: 10/10`
   - `SUITE6_COUPLING_AND_ADAPTIVE: 10/10`
   - `TOTAL: 60/60`
   - `FNV1A_64: bde3449029656800`
   - `STATUS: PASS_ALL` (exit 0)

2. `python3 -I -B -O verify_robust_junta.py`
   - Identical output: `60/60`, `FNV1A_64: bde3449029656800`, `STATUS: PASS_ALL` (exit 0)

3. `gcc -O2 -std=c99 -Wall -Wextra -Werror -o /tmp/verify_rj verify_robust_junta.c && /tmp/verify_rj`
   - Zero warnings (`diff_coords[16] = {0}` initialized).
   - Identical output: `60/60`, `FNV1A_64: bde3449029656800`, `STATUS: PASS_ALL` (exit 0)

4. `python3 -I -B check_independent_robust_junta.py` and `-I -B -O`
   - Identical output (`IRJ_DIFF=0`), `STATUS: ALL_OK` (exit 0), incl. `C1`--`C7` and `C4b_ETA_FAILS_AT_K19`.

5. `RobustJuntaLB.lean`
   - `lean` binary not installed in this build environment; `RobustJuntaLB.lean` and `RobustJuntaLB.axioms.out` are carried forward verbatim without re-execution.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25619655
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
