# Run Record

- Date: 2026-12-22
- Level: Third hentriacontic level (`M_Y = 3^96`, `M_D = 3^93`, tested range `0 <= k <= 119`)
- Harmonic block engine: `B_20 = 3^20 = 3486784401` (`defect_20 mod 3^96 = 0`)
- Verifier: `verification/verify_mod6362685441135942358474828762538534230890216321_hentriacontic.py`
- Dual-mode check: `python3 -I -B` vs `python3 -I -B -O` → `DIFF=0`
- Result: `PASSED=64 FAILED=0`, `VERIFY_STATUS=PASS`
- Wall time (`-I -B -O`): `6.453 s`
- Stdout SHA-256: `4da5a519fae52bf6b63bbe707251d1d0d61d7a87f7405bc35591ba18c65c90ed`
- Synthetic mutations: `--mutate 1 -> RC=1`, `--mutate 2 -> RC=1`, `--mutate 3 -> RC=1`
- Figure script: `paper/generate_fig.py` (`pathlib.Path` only, zero `import os`)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25513254
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
