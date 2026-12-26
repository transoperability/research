# RUN_RECORD — MOD4638397686588101979328150167890591454318967698009-TRITRIACONTIC (v1.0.1)

- **Date:** 2026-12-25
- **Concept DOI:** `10.5281/zenodo.25541901` (previous version v1.0.0: `10.5281/zenodo.25541902`)
- **Modulus:** `M_Y = 3^102 = 4638397686588101979328150167890591454318967698009`, `M_D = 3^99 = 171792506910670443678820376588540424234035840667`
- **Engine:** Carried-over `B_21 = 3^21 = 10460353203` (`d_21 = 0 mod 3^102`, exact `v_3(d_21) = 104 = 5*21 - 1`, leading digit `2 mod 3`)
- **Verification script:** `verification/verify_mod4638397686588101979328150167890591454318967698009_tritriacontic.py`
  - `python3 -I -S -B -W error`: `rc=0`, `PASSED=77 FAILED=0`, `VERIFY_STATUS=PASS`
  - `python3 -I -S -B -O -W error`: `rc=0`, byte-identical (`diff -u` = 0 bytes)
  - Stdout SHA-256: `13f739a98ee3b633f1f70fef2bf421d4f81c32d0eb69dff00d282498a3d1b53a`
  - Data mutations: `--mutate 1` (`rc=1`), `--mutate 2` (`rc=1`, 7 failures from `Q_dict_33[2] + 1`), `--mutate 3` (`rc=1`)
  - CLI rejection: `--mutate 99` (`rc=2`), `--bogus` (`rc=2`)
- **Figure script:** `paper/generate_fig.py` -> `paper/fig1_tritriacontic_3p102.pdf` (37,210 bytes)
- **Manuscript:** `paper/main.tex` -> `paper/main.pdf` (4 pages A4, 297,233 bytes, zero Overfull/Underfull boxes, zero LaTeX errors)
- **Historical v1.0.0 PDF sizes (for provenance):** candidate build 273,524 bytes; deposited v1.0.0 PDF 110,151 bytes (`31b3fc42fe6c85ebc966752b2ae972ac3f57d7b9cc928704486a40e75ddd45d1`).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25623783
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
