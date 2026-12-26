# Run record — version 1.0.3, 19 December 2026

Fresh unpack verification of `physica-isospectral-n9-1.0.3.zip` into an empty directory (`paper/main.pdf`, 6 pages, pdfTeX).

| Check | Result | Notes |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 11/11 OK (single root `SHA256SUMS`, 0 unmanifested files) |
| `python3 -I -S -B verification/verify_detT_and_length_assumptions.py` | PASS | 0-diff vs `-I -S -B -O`; Propositions 1–3 exact rational checks |
| `python3 -I -S -B verification/check_n9_groups_v2.py` | PASS | 0-diff vs `-I -S -B -O`; `PHYSICA_CHECK_OK groups=316 pairs=305 triplets=10 quads=1 mismatch=0` |
| `python3 -I -S -B verification/replay_n9_recount_20261201.py` | PASS | 0-diff vs `-I -S -B -O`; 316 groups, 644 distinct masks, 59 degree-two-free groups |
| `pdflatex main.tex` (3 passes) | PASS | 0 warnings, 0 overfulls, 6 pages |

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25395047
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
