# Build and Verification Record (v1.0.0)

- Date: 2027-01-01
- Engine: `pdflatex -interaction=nonstopmode` (3 passes)
- Output: `abelian-gaps-1.0.0.pdf` (106244 bytes, 6 pages, A4, 0 errors, 0 warnings, 0 overfull/underfull boxes)
- Verifier: `verify_abelian_gaps.py` (Python 3, stdlib `sys` only, pure integer arithmetic)
  - `python3 -I -S -B -W error verify_abelian_gaps.py`: exit `0`
  - `python3 -I -O verify_abelian_gaps.py`: exit `0`, byte-identical stdout
  - Stdout SHA-256: `e2ae9984b79a91ee4a42eeaedff1e5b3f20c78a65c468c62cf8fe6e400a92e73`
  - Negative controls `--negative 1..4`: exit `1, 1, 1, 1`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25863150
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file abelian-gaps-1.0.0.pdf was typeset again with its DOI: 106244 bytes, SHA-256 cff3a7c79d9fa02af5d6033e38fcd2b77dd97826b52d6a22f43f2a066a5f7a0d. SHA256SUMS lists the deposited bytes.
