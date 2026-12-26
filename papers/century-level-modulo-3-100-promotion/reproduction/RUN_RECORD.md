# Run Record (v1.0.1)

- **Date:** 2026-12-24
- **Archive version:** 1.0.1 (Concept DOI `10.5281/zenodo.25542115`, prior release v1.0.0 `10.5281/zenodo.25542116`)
- **Verifier:** `verification/verify_mod515377520732011331036461129765621272702107522001_dotriacontic.py`
- **Moduli:** `M_Y = 3^100 = 515377520732011331036461129765621272702107522001`, `M_D = 3^97 = 19088056323407827075424486287615602692670648963`
- **Normal run (`-I -B`):** exit `0`, `PASSED=80 FAILED=0`, `VERIFY_STATUS=PASS`
- **Optimized run (`-I -B -O`):** exit `0`, `PASSED=80 FAILED=0`, `VERIFY_STATUS=PASS`
- **Dual-mode diff:** 0 bytes (`cmp -s` passed)
- **Stdout SHA-256:** `2a7b2d503be16413f3d5f3dfecf2b1a77a1a8b8cd0538249e3f855e806fe9758`
- **Negative controls:**
  - `--mutate 1`: exit `1` (`FAIL: T_100`)
  - `--mutate 2`: exit `1` (`FAIL: Q2187_31_new_k103`)
  - `--mutate 3`: exit `1` (`FAIL: B21_defect_v3_104`)
  - `--negative`: exit `1` (`FAIL: T_100`)
  - `--bogus`: exit `2` (`ERROR: invalid arguments: ['--bogus']`)
- **PDF build:** `pdflatex` (2 passes), A4, 5 pages, 0 errors, 0 Overfull `\hbox`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25612378
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
