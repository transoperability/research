# Build and Verification Record (v1.0.0)

- Date: 2027-01-01
- Engine: `pdflatex -interaction=nonstopmode -halt-on-error -jobname=catalan-residue-signs-1.0.0 main.tex` (3 passes)
- Output: `catalan-residue-signs-1.0.0.pdf` (7 pages, A4, 111521 bytes, 0 errors, 0 warnings, 0 overfull/underfull boxes)
- Verifier: `verify_catalan_residues.py` (Python 3, stdlib `sys` only, pure integer arithmetic)
  - `python3 -I -S -B -W error verify_catalan_residues.py`: exit `0`
  - `python3 -I -S -B -O -W error verify_catalan_residues.py`: exit `0`, byte-identical stdout (266 bytes)
  - Stdout SHA-256: `4e9a79516e3b11265c91819030d0145076c71ef6df8269c36bd34dbd07f455e5`
  - Negative controls `--negative 1..4`: exit `1, 1, 1, 1`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25868546
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file catalan-residue-signs-1.0.0.pdf was typeset again with its DOI: 111521 bytes, SHA-256 0dde87c310ed6839a3e27f5e697c3644552c964469f579637f0107258ac22680. SHA256SUMS lists the deposited bytes.
