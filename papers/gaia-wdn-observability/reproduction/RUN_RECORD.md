# Run record — version 1.0.4, 19 December 2026

Fresh unpack verification of `gaia-wdn-observability-1.0.4.zip` into an empty directory (`paper/main.pdf`, 18 pages, pdfTeX).

| Check | Result | Notes |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | All bundled files verified OK, 0 unmanifested files |
| `python3 -I -S -B verification/check_gaia_witnesses_v2.py` | PASS | 0-diff vs `-I -S -B -O`; `WITNESS_OK LTown k=126 N=1694 M=True Mbar=True` |
| `python3 -I -S -B verification/verify_wdn_exact.py` | PASS | 0-diff vs `-I -S -B -O`; `SUPPORTS LTown: 1694 rows per pattern, zero white states in both` |
| `python3 -I -S -B verification/verify_min_placement_count.py` | PASS | 0-diff vs `-I -S -B -O`; Bareiss + CRT exact match; `ALL_MIN_PLACEMENT_COUNTS_VERIFIED` |

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25394244
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
