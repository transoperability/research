# Run Record — Mod-19683 Excess-5 Laurent Tower (v1.0.0)

- Date: 2026-12-19
- Verifier: `verification/verify_mod19683_exc5.py` (Python 3 stdlib only, zero floats/asserts/eval/exec)
- Normal mode (`python3 -I -B`): exit 0, `CHECKS_PASSED: 31/31`, wall time `0.043 s`
- Optimized mode (`python3 -I -B -O`): exit 0, byte-identical (`DIFF=0`)
- Stdout SHA-256: `a0f007e1a6dbd3b02faee0f8b28128fef9369b70d011f297dec282947dcea8b9`
- Negative mutations:
  - `perturb_S10`: exit 1 (`FAIL: exact_S_mod19683_10`)
  - `perturb_Q27_sq`: exit 1 (`FAIL: Q27_sq_mod27`)
  - `assume_alternating_d2`: exit 1 (`FAIL: exc5_mod19683_r0_q1`)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25408738
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
