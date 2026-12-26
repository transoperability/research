# Run record — version 1.0.6, 25 December 2026

Fresh verification of `musica-perfectly-balanced-3pq-duality-1.0.6`.

| Step | Result | Last line |
| --- | --- | --- |
| python3 -I -B / -O -I -B verification/verify_perfect_balance_3pq_20261202.py | PASS | PB3PQ_PASS checks=7 fails=0 min_mats=180 triples=24 w29_37_39=216 z385=True ref_wit=3 cex=4 |
| python3 -I -B / -O -I -B verification/verify_perfect_balance_3pq_v2.py | PASS | PB3PQ_V2_PASS checks=9 fails=0 sizes180=27 sizes72=13 phase_freqs=1632 seed_slices=7/3/5 z165=47/57/61 |
| pdflatex -interaction=nonstopmode main.tex (3-pass, SOURCE_DATE_EPOCH=1798185600) | PASS | 0 errors, 0 warnings, 0 overfulls, 13 pp. |
| sha256sum -c SHA256SUMS | PASS | 11/11 OK; file set equals list |

## Version notes

- Version 1.0.6 addresses the two must-fix items, all three recommended items, and two upgrade notes from the 25 December 2026 review of version 1.0.5.
- Both archived verifiers (`verify_perfect_balance_3pq_20261202.py`, `verify_perfect_balance_3pq_v2.py`) are unchanged (identical SHA-256 hashes to v1.0.5).
- Prior published archive (v1.0.5): https://doi.org/10.5281/zenodo.25621818

## Release build

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25631801
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
