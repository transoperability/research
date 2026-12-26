# Verification Run Record

- Date: 2026-12-22 (Version 1.0.2)
- Script: verification/verify_mod1594323_quartic.py
- Imports: fractions, sys (read-only, zero floats, zero asserts, zero eval/exec, zero file writes)
- Dual-mode run:
  - `python3 -I -B verification/verify_mod1594323_quartic.py` -> exit 0 (0.142 s)
  - `python3 -I -B -O verification/verify_mod1594323_quartic.py` -> exit 0
  - DIFF: 0 (byte-identical)
  - Stdout SHA-256: `5f57e5aa3080cb9324cd868cd445b88498533a5b416dccab6a534d54ee98df76`
  - Result: 56/56 PASS
- Adversarial mutation tests (all exit 1):
  - `perturb_T11`: FAIL: T_11 mod 1594323
  - `perturb_quartic_coeff`: FAIL: quartic law vs direct Hensel 0<=k<120
  - `wrong_s5_lock`: FAIL: s=9t+5 t=0 q'=154 k=337165

- Post-release review (1.0.2): updated Table 1 (rows $3^7, 3^8, 3^9, 3^{11}, 3^{12}, 3^{13}$), Figure 1 title, and Open Questions item 2; verifier unchanged and re-verified (`56/56 PASS`, dual-mode `DIFF=0`).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25552897
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25603458
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
