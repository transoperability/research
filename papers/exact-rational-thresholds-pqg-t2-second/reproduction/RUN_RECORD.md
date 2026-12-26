# RUN_RECORD — INTAKE-FLAG-11 (1.0.0)

- Date: 2026-12-17 KST
- LaTeX Engine: pdfTeX 3.141592653-2.6-1.40.24 (3-pass `pdflatex`)
- Executed Verifiers (this build):
  - `python3 -I -B` vs `-I -B -O` `verification/verify_nakata_t2_threshold.py`: DIFF=0, `EXAMINED= 1017 EXPECTED= 1017`, `PY_VERIFY_STATUS=PASS pos=1014_1014 neg=3_3 checks=1017_1017`
  - `python3 -I -B` vs `-I -B -O` `verification/verify_nakata_e4star_2925_5zero.py`: DIFF=0, `EXAMINED= 670 EXPECTED= 670`, `PY_VERIFY_STATUS=PASS pos=667_667 neg=3_3 checks=670_670`
  - `python3 -I -B verification/verify_nakata_e4star_2925_5zero.py --negative-control`: exit code 1 (`NEGATIVE_CONTROL_CLI_TRIGGERED=PASS false_e4=28/25 gap_scaled=-449/15000`)
- Archived (not re-executed in this build sandbox): ISO C99 checker and Lean 4 formal proof scripts (included intact from sealed source archive).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25340839
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
