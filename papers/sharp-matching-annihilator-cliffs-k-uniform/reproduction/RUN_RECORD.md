# RUN_RECORD — Version 1.0.3

- Date: 2026-12-23
- Baseline: public version 1.0.2 (`doi:10.5281/zenodo.25484140`, Concept DOI `doi:10.5281/zenodo.25328095`)
- Verifier 1 (`verify_intake_flag07.py`): `python3 -I -S -B -W error` vs `-O -W error` -> `EC1=0 EC2=0 ERR1=0 ERR2=0 DIFF=0`, `SUMMARY_PASS=True TESTS_PASSED=8/8`
- Verifier 2 (`verify_thm6_prime_m2.py`): `python3 -I -S -B -W error` vs `-O -W error` -> `TC1=0 TC2=0 ERR1=0 ERR2=0 DIFF=0`, `THM6_PRIME_STATUS=PASS ce_j2=(2,4) ce_j3=(1,6) cases=6 grid_violations=0`
- Repaired Subcase `(ii.c)` path check (`j=2..6`): `disjoint=True, decomps=1` for all five values of `j`.
- PDF compilation: 3-pass `pdflatex -interaction=nonstopmode paper.tex` (exit `0`, 10 pages, A4, 0 overfull boxes, 0 undefined references). Visual inspection clean on pp. 1, 4, 5, and 9.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25648060
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
