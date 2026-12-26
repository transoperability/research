# Run Record

- Target: MOD19088056323407827075424486287615602692670648963-DOTRIACONTIC (1.0.1)
- Date: 2026-12-25
- Precision: M_Y = 3^97, M_D = 3^94, block engine B_20 = 3^20 = 3486784401 (quadratic defect v_3 = 99, leading digit 2)
- Compiled PDF: `paper/main.pdf` — 307,748 bytes, 4 pages A4, 0 warnings/errors/overfull/underfull (`pdflatex`, 3 passes)
- Verification: dual-mode pure standard library (`math`, `sys`), read-only, zero floats, deterministic across `-I -B` and `-I -B -O`.
- Standard mode (`python3 -I -B verification/verify_mod19088056323407827075424486287615602692670648963_dotriacontic.py`): exit 0, stderr 0 bytes, `PASSED=77 FAILED=0`, `VERIFY_STATUS=PASS`
- Optimized mode (`python3 -I -B -O verification/verify_mod19088056323407827075424486287615602692670648963_dotriacontic.py`): exit 0, stderr 0 bytes, byte-identical (`DIFF=0`)
- Stdout SHA-256: `e9eb618e10c7fe6697cfe95f6a69ec243157997873f82c03c5414d8aa3694366`
- Negative controls: `--mutate 1` (exit 1, `PASSED=76 FAILED=1`), `--mutate 2` (exit 1, `PASSED=76 FAILED=1`), `--mutate 3` (exit 1, `PASSED=76 FAILED=1`)
- CLI validation: `--mutate 99`, `--mutate x`, `--bogus` each exit 2

## Release build

- Concept DOI: https://doi.org/10.5281/zenodo.25540645
- Prior released version: 1.0.0, https://doi.org/10.5281/zenodo.25540646
- Current revision: 1.0.1 (recompiled cleanly from updated `paper/main.tex`)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25618716
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
