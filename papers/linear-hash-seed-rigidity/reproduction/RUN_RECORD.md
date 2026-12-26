# Run record — version 1.0.2, 14 December 2026

These checks describe the submitted source bundle. The deposited PDF was typeset again with the assigned DOI. SHA256SUMS covers the other files of the deposited archive.

| Step | Result | Details |
| --- | --- | --- |
| `shasum -a 256 -c SHA256SUMS` | PASS | 10/10 OK; the manifest excludes itself |
| Baseline immutable verifier (`verification/verify.py`) | PASS | Byte-identical to version 1.0.1 |
| `python3 -I -B verification/verify.py` | PASS | `PASS six dimensions, including both sides of n=2m` |
| `python3 -I -B verification/verify_general_field_and_mrd.py` | PASS | `LINEAR_HASH_GENERAL_VERIFIED fp_cases=5 swap_nonsubspace=4 hall_f3_mrd=9/9 hall_nonadditive_shifts=9/9 negative_checks=2/2` |
| `python3 -I -B -O verification/verify_general_field_and_mrd.py` | PASS | Identical output to `-I -B` (`floats=0, asserts=0, divs=0`) |
| `pdflatex paper/main.tex` (2 passes) | PASS | 0 warnings, 0 overfull hboxes, 7 pages |
| Public-bundle hygiene scan (all text files + `pdftotext paper/main.pdf`) | PASS | 0 hits |
