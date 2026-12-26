# Run record — version 1.0.2, 13 December 2026

Fresh unpack verification of `ethos-lex-condorcet-symmetric-dim3-1.0.2.zip` into an empty directory.

| Step | Result | Summary |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 13/13 OK; file set matches manifest |
| `python3 -I -B verify_condorcet_certs.py` (and `-O`) | PASS | 13/13 exact rational actions `< 1/2`, 2 positive profiles, 3/3 tamper checks rejected |
| `python3 -B replay_condorcet.py` (and `-O`) | PASS | 14 triple orbits, 70 rows, 1,490 columns, 552 surviving assignments certified at `3/8` |
| `python3 -I -B verification/verify_two_seat_fourcycles.py` (and `-O`) | PASS (0-diff) | `TWO_SEAT_FOURCYCLES_PASS pair_orbits=8 rows=42 ranking_orbits=10080 unique_cols=4422 cross_pairs=16 ex2_pairs=[(4, 28)] ex2_triples=[(2, 8), (3, 40), (4, 8)] ex1_pairs=[(3, 14), (4, 14)] control_min_pair=3/8 ast_audit=OK` |
| `pdflatex -interaction=nonstopmode main.tex` (x3) | PASS | 0 warnings, 0 errors, 0 overfulls, 11 pages; standalone PDF byte-identical to `paper/main.pdf` |

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25533611
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
