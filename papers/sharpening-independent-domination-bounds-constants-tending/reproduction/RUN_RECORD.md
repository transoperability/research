# Build and Verification Record (v1.0.0)

- Date: 2027-01-01
- Engine: `pdflatex -interaction=nonstopmode -halt-on-error` (3 passes)
- Output: `inddom-bounds-1.0.0.pdf` (7 pages, A4, 0 errors, 0 warnings, 0 overfull/underfull boxes)
- Verifier: `verify_inddom_bounds.py` (Python 3, stdlib `sys` only, pure integer arithmetic)
  - `python3 -I -S -B -W error verify_inddom_bounds.py`: exit `0`
  - `python3 -I -S -B -O verify_inddom_bounds.py`: exit `0`, byte-identical stdout (1,032 bytes)
  - Stdout SHA-256: `dbd9907ddbf46efeb9437d0e325b191ab2db27e470e33d5627cfe72ebe00bec8`
  - Negative controls `--negative 1..4`: exit `1, 1, 1, 1`
  - Invalid arguments `--negative 99`, `--bogus`: exit `2, 2`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25867475
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file inddom-bounds-1.0.0.pdf was typeset again with its DOI: 116650 bytes, SHA-256 d2a5e54176afb2ad2e33b2715b9d84cf58ed5798b1bb850e65f057a8139f5e26. SHA256SUMS lists the deposited bytes.
