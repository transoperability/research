# Run Record

- Package: `MOD523347633027360537213511521-OCTADECIC`
- Version: `1.0.1`
- Date: `2026-12-24`
- Verifier: `verification/verify_mod523347633027360537213511521_octadecic.py`
- Standalone dual-mode verifier (`python3 -I -B` vs `-I -B -O`): `passed=88 failed=0` (`rc=0` in both modes, 0-byte diff; stdout SHA-256 `65117bc82aa66aaf342dba8061aa2ee9ff5ae458a676f4fb72d233c71e8edb12`).
- New exact-divisibility checks added in v1.0.1:
  - `T_div_27_all`: `T[k] % 27 == 0` for all `2 <= k <= 120`
  - `y_minus_gamma_div_27_all`: `((y[k] - gamma[k]) % MOD_Y) % 27 == 0` for all `0 <= k < 120`
  - `eval_exact_div_all`: `cw[k] % (3 ** vd0) == 0` and `total % (3 ** vden) == 0` inside `eval_yk_fast`
- Reproducible built-in CLI mutation and invalid-arg checks:
  - `--mutate 1`: `rc=1`, `FAIL: c18_u3 (got=2, expected=1)`, `passed=87 failed=1`
  - `--mutate 2`: `rc=1`, `FAIL: heptadecic_only_mismatches (got=39, expected=38)`, `passed=87 failed=1`
  - `--mutate 3`: `rc=1`, `FAIL: B12_BS1_minus_B2e2_mod_3p58 (got=0, expected=1)`, `passed=87 failed=1`
  - `--negative`: `rc=1`, `FAIL: c18_u3 (got=2, expected=1)`, `passed=87 failed=1`
  - `--bogus`: `rc=2`, `usage error: unknown argument '--bogus'`
- PDF build: `paper/main.pdf`, 5 pages (A4), 359,020 bytes, 0 LaTeX errors, 0 Overfull `\hbox`.
- Prior release reference: v1.0.0, https://doi.org/10.5281/zenodo.25542240 (Concept DOI: https://doi.org/10.5281/zenodo.25542239).
- Metadata note: The live v1.0.0 Zenodo metadata title appends a subtitle (`": First Octadecic Level, Zero-Gap Q9(σ)^(18), and B = 3^(11) Stability"`) absent from and contradicted by this manuscript; the manuscript title remains *Exact Modulo $3^{56}$ Octadecic Lift of the Generating Series $y(\sigma)$*.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25612416
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
