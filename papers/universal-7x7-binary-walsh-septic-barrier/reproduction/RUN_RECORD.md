# Run Record — 1.0.1

- Date: 2027-01-01
- Title: Universal 7x7 Binary Walsh Septic Barrier in F2-4 and Pure-Z S5 Spectral Releases across F5-2, F5-3, and F5-4
- Zenodo record: https://doi.org/10.5281/zenodo.25421687
- Concept record: https://doi.org/10.5281/zenodo.25421686
- Manuscript build: 3-pass `pdflatex` on `paper/main.tex` -> `paper/main.pdf` (3 pages, A4, 81343 bytes, SHA-256 `0dd516e30fcaaec0eb4a2b7757dc57bbc1d614e7ffc8fdcbd62e92bffe01ee3e`), 0 errors, 0 undefined references, 0 overfull hbox warnings.
- Visual inspection: 150 DPI rendered pages 1-3 inspected; author block, abstract, Table 1, Theorems 1-2, proofs, and references verified clean.
- Verification script: `evidence/verify.py` (SHA-256 `596e5204b2a790fa6dd8c39d9497eae10bfeae19f165f0650662d4239eadc694`)
  - `python3 -I -B -W error evidence/verify.py` -> exit 0 (`ALL_CHECKS_PASSED`)
  - `python3 -I -O -B -W error evidence/verify.py` -> exit 0 (`ALL_CHECKS_PASSED`)
  - Dual-mode stdout diff: 0 bytes
  - Stdout SHA-256: `4132bc432bd281ec60ba7fcc58362e3a792ba0e944b6146613014a1b601bc1d2`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25860380
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 81343 bytes, SHA-256 0dd516e30fcaaec0eb4a2b7757dc57bbc1d614e7ffc8fdcbd62e92bffe01ee3e. SHA256SUMS lists the deposited bytes.
