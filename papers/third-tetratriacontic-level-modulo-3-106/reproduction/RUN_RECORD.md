# Run Record — Third Tetratriacontic Level Modulo $3^{106}$

- **Modulus ($M_Y$):** `3^106 = 375710212613636260325580163599137907799836383538729`
- **Reduced difference modulus ($M_D$):** `3^103 = 13915193059764305937984450503671774362956903094027`
- **Version:** `1.0.1` (24 December 2026)
- **Concept DOI:** `10.5281/zenodo.25542715` (previous version 1.0.0: `10.5281/zenodo.25542716`)
- **Engine:** `B_22 = 3^22 = 31381059609` (`d_22 = 0 mod 3^106`, exact `v_3(d_22) = 109`, leading digit `2 mod 3`)
- **Result:** Septuple 100% active layer closure across `m = 28..34` (`406/406`, zero gaps remaining)
- **Verifier:** `verification/verify_mod375710212613636260325580163599137907799836383538729_tetratriacontic.py`
  - Checks: `99/99 PASS` (`PASSED=99 FAILED=0`, `VERIFY_STATUS=PASS`)
  - Added exact checks: `quartic_factor_res_w0..w3`, `S_defining_quadratic_exact`, `T_div27_all_k`, `c_35_exact_v3_103`, `y_minus_gamma_div27_all_k`, and direct partial-sum comparison against `d_exact`
  - Dual-mode (`-I -B` vs `-I -B -O`): `0-byte diff`, empty stderr
  - Stdout SHA-256: `f6a71e402abbb5284f8483346fa0e8fb06488b1ea315b60909f3a7c9458af94f`
  - Mutation tests (`--mutate 1, 2, 3`): exit code `1` each (`PASSED=98 FAILED=1 | VERIFY_STATUS=FAIL`); unknown CLI arguments: exit code `2`
- **PDF:** `paper/main.pdf` (`4 pages`, `A4`, `363,194 bytes`, 2-pass `pdflatex` log: exit `0`, zero errors, zero overfull `\hbox`)
- **Figure:** `paper/fig1_tetratriacontic_3p106.pdf` (`35,619 bytes`)
- **Scope:** Exact arithmetic over tested range `0 <= k <= 119` modulo `3^106` / `3^103`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25611974
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
