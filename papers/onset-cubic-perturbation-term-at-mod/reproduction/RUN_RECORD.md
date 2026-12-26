# Run Record — Mod-59049 Cubic Perturbation Law (v1.0.0)

- Date: 2026-12-19
- Verifier: `verification/verify_mod59049_cubic.py` (Python 3 stdlib: `fractions`, `sys`; zero floats/asserts/eval/exec)
- Normal mode (`python3 -I -B`): exit 0, `CHECKS_PASSED: 29/29`, wall time `0.106 s`
- Optimized mode (`python3 -I -B -O`): exit 0, byte-identical (`DIFF=0`)
- Stdout SHA-256: `de25f435ff97c4dd7def67226f4b4bbcd8039501021e587f2da7b7ae5bab7798`
- Negative mutations:
  - `perturb_T9`: exit 1 (`FAIL: exact_T_mod59049_9`)
  - `drop_cubic_term`: exit 1 (`FAIL: mod59049_cubic_closed_form_0_119`)
  - `perturb_Q3_cube`: exit 1 (`FAIL: Q3_cube_frobenius_mod3`)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25409648
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
