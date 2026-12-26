# Run Record — beam-constants-recheck-1.0.2

## Primary Reference

- Bowen, W. P., Arora, N., Bawden, N., Carey, B. J., and Meng, C.,
  *Absolute thermodynamic limit to force sensing*,
  `arXiv:2612.34069v1` [physics.app-ph] (cross-list `cond-mat.mes-hall`),
  78 pp. with supplement (2026).
- Blevins, R. D., *Formulas for Natural Frequency and Mode Shape*,
  Van Nostrand Reinhold (1979), Chapter 8 beam eigenvalue tables (ref. [99] in Bowen et al. 2026).

## Verification Results (v1.0.2, executed 2026-12-26)

1. `verification/check_independent_beam_closures.py`
   - Normal (`python3 -I -S -B -W error`): `MODE=NORMAL 7/7 PASS VERDICT=PASS`, exit `0`, stderr `0` bytes.
   - Optimized (`python3 -O -I -S -B -W error`): byte-identical stdout (`DIFF=0`), stderr `0` bytes.
   - Mutation checks (`--mutate 1..5`): all five rejected, exit `1`.
   - Invalid flag (`--bogus`): usage error, exit `2`.
2. `verification/verify_beam_closures.py`
   - Normal (`python3 -I -S -B -W error`): `SUMMARY: 8/8 PASS | VERDICT: PASS`, exit `0`, stderr `0` bytes.
   - Optimized (`python3 -O -I -S -B -W error`): byte-identical stdout (`DIFF=0`), stderr `0` bytes.
   - Negative control (`--negative`): exit `1`.
   - Invalid flag (`--bogus`): usage message and exit `2` (unified with `check_independent_beam_closures.py`).
   - Reference `verification/verify_beam_closures.out` refreshed to match updated `SCRIPT_SHA256`.
3. `verification/BeamClosures.lean`
   - Pure `Init` Lean 4 scope: integer coefficient identities, quartic monotonicity, and exact integer propagation of rational endpoints only (no `cos`/`cosh`, certifies no transcendental root).
   - Contains `#print axioms` statements; `lean` compiler binary is not installed in the build sandbox, so axiom output was not executed in this build. Checksum matches the source archive verbatim.

## Build Hygiene

- 3-pass `pdflatex` with `set -e`: 6 pages US Letter, `LOG_CLEAN=YES` (`OVERFULL_COUNT=0`, `UNDERFULL_COUNT=0`, `UNDEF_REFS=0`).
- Single top-level directory `beam-constants-recheck-1.0.2/`.
- Single root `SHA256SUMS` file with folder-prefixed paths.
- Concept DOI: `10.5281/zenodo.25616728`.
- Previous version (1.0.1): `10.5281/zenodo.25644273`.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25646813
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
