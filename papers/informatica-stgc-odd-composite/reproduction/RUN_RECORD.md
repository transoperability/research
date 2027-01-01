# Run record — version 1.0.2, 13 December 2026

| Step | Result | Last line |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | All 9/9 files OK |
| `python3 -I -B verification/verify_stgc_20261201.py` | PASS | STGC_PASS ... ccr_opt_m9=262044 ... ccr_m15_count=17895679 m9_omitted=14448 irr_n6=24 |
| `python3 -I -B verification/verify_stgc_m21_and_parity_20261213.py` | PASS | STGC_M21_PARITY_VERIFIED: odd_m=3..199(99/99) m21_rfull=52357696365 m21_short_verts=(1,1,9) m21_arcs=(49929,149796,349504) m25_rfull=11258999068416 PASS |
| `pdflatex main.tex` (x2) | PASS | 0 errors, 0 warnings, 0 overfulls |

## Release verification, 15 December 2026
Python replay with and without optimization produced identical output. The final PDF was compiled with Tectonic. The manifest covers every file except itself.
