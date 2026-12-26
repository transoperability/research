# Run record — version 1.0.2, 15 December 2026

Clean-room verification of `mathematica-es7-1.0.2`:

| Step | Result | Last line |
| --- | --- | --- |
| `python3 -I -B witnesses/verify_es7_20261201.py` | PASS | `ALL STANDALONE VERIFICATIONS PASSED` |
| `python3 -I -B -O witnesses/verify_es7_20261201.py` | PASS | `ALL STANDALONE VERIFICATIONS PASSED` |
| `python3 -I -B witnesses/verify_es7_p32.py` | PASS | `P32 WITNESS VERIFIED: 3365856 seven-point subsets.` |
| `python3 -I -B -O witnesses/verify_es7_p32.py` | PASS | `P32 WITNESS VERIFIED: 3365856 seven-point subsets.` |
| `python3 -I -B witnesses/verify_es7_minimality_20261213.py` | PASS | `MINIMALITY AND EQUIVALENCE VERIFIED: 8 signotope tuples, 4 irredundant indicator clauses, ES(4)=5` |
| `python3 -I -B -O witnesses/verify_es7_minimality_20261213.py` | PASS | `MINIMALITY AND EQUIVALENCE VERIFIED: 8 signotope tuples, 4 irredundant indicator clauses, ES(4)=5` |
| `pdflatex -interaction=nonstopmode paper/main.tex` | PASS | `0 errors, 0 warnings, 0 overfulls, 4 pages` |

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25637940
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
