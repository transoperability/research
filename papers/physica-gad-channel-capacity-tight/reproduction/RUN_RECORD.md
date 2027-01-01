# Run record — version 1.0.2, 14 December 2026

The exact checks below were repeated for this release.

| Step | Result | Last line |
| --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | 8/8 OK; the file set equals the list |
| /usr/bin/python3 -I -B verification/verify_gad_capacity_20261202.py | PASS | GAD_CAPACITY_PASS cases=7 strict_beat=7 exact_interval_rat=True boundary_checks=1 infeasible_checks=3 |
| /usr/bin/python3 -I -B -O verification/verify_gad_capacity_20261202.py | PASS | Identical byte-for-byte output (`diff` exit 0) |
| pdflatex -interaction=nonstopmode main.tex (x2) | PASS | 0 warnings, 0 errors, 12 pages |

## Release verification, 15 December 2026
Python replay with and without optimization produced identical output. The final PDF was compiled with Tectonic. The manifest covers every file except itself.
