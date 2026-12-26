# Run record — version 1.0.3, 19 December 2026

Clean-room verification of `anthropos-mfhg-popularity-separation-1.0.3`:

| Step | Result | Scope / Notes | Last line |
| --- | --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 12/12 files verified | `12/12 OK` |
| `python3 -I -B verification/verify_mfhg_comparisons.py` (and `-O`, `-I -S -B`) | PASS | Pure stdlib (`fractions`, `sys`); `DIFF=0`, 0 `assert` | `PASS: verify_mfhg_comparisons (6/6 exact checks, 0 floats, 0 asserts)` |
| `python3 -I -B verification/verify_mfhg_grand_n10.py` (and `-O`, `-I -S -B`) | PASS | Pure stdlib (`itertools`, `json`, `pathlib`); `DIFF=0`, 0 `assert` | `PASS: verify_mfhg_grand_n10 (-O immune, pure-integer): POSITIVE_CHECK(FHG K_4,K_6) + BOUNDARY_CHECK(weak MFHG K_4,K_6) OK; n=4 exact exclusion patterns=28561 max_margin_sum=4<7; P_3 fixed=6/6; archived_cpsat_records=10.` |
| `python3 -I -B verification/verify_mfhg_separation.py` (and `-O`, `-I -S -B`) | PASS | Pure stdlib (`json`, `os`, `sys`, `fractions`); `DIFF=0`, 0 `assert` | `PASS: verify_mfhg_separation (-O immune): 6 exact witnesses, 6 exhaustive censuses, 4/4 tamper rejections, POSITIVE_CHECK+BOUNDARY_CHECK Gilboa Sec 6 & K_4..K_6 PASS.` |
| `pdflatex` (3 passes, `pdfTeX-1.40.24`, `Fri Dec 18 18:00:53 2026 UTC`) | PASS | 16 pp. US Letter, `352651` bytes, SHA-256 `a792273f79318b0e738be1bf94e0604c80aee5278eca17b4e8a78ef968c63d9f` | `Output written on main.pdf (16 pages, 352651 bytes).` |

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25395112
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
