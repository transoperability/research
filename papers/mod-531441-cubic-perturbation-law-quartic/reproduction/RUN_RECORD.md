# Verification Run Record

- Date: 2026-12-19
- Script: verification/verify_mod531441_exc5.py
- Imports: fractions, sys (read-only, zero floats, zero asserts, zero eval/exec, zero file writes)
- Dual-mode run:
  - `python3 -I -B verification/verify_mod531441_exc5.py` -> exit 0 (0.080 s)
  - `python3 -I -B -O verification/verify_mod531441_exc5.py` -> exit 0
  - DIFF: 0 (byte-identical)
  - Stdout SHA-256: `cbb5ae4b23037ea8cf5e2d5813a722253936a8f87c2ae5a9edc8b4430d43e441`
  - Result: 48/48 PASS
- Adversarial mutation tests (all exit 1):
  - `perturb_T10`: FAIL: T_10 mod 531441
  - `perturb_Q_cube`: FAIL: Q_27^3 mod 27
  - `wrong_d3_rule`: FAIL: quadruple-vanish s=2 q'=73 k=160018

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25410906
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
