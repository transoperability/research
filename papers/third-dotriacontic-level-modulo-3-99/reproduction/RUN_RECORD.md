# Run Record

- **Date:** 2026-12-22
- **Modulus:** $M_Y = 3^{99} = 171792506910670443678820376588540424234035840667$ ($M_D = 3^{96} = 6362685441135942358474828762538534230890216321$)
- **Verifier:** `verification/verify_mod171792506910670443678820376588540424234035840667_dotriacontic.py`
- **Dual-mode verification (`-I -B` vs `-I -B -O`):** `PASSED=74 FAILED=0`, `VERIFY_STATUS=PASS`, `DIFF=0`
- **Stdout SHA-256:** `57d030c15bdc616bcf15480de0f6ca9b3e91a998afd51faf97eb915ef33e754f`
- **Adversarial controls:** `--mutate 1` (`rc=1`, `FAIL: T_99`), `--mutate 2` (`rc=1`, `FAIL: Q27_32_new_14_entries`), `--mutate 3` (`rc=1`, `FAIL: B20_defect_zero_mod3p99`)
- **PDF build:** `paper/main.pdf` (3 pages, A4, 0 errors, 0 Overfull/Underfull)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25540532
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
