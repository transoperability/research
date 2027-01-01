# Build and Verification Record (v1.0.3)

- **Manuscript:** `Quadratic Type Excess and Fixed-Drop Lifting in Numerical Semigroups`
- **Version:** `1.0.3` (Concept DOI `10.5281/zenodo.25468031`, earlier v1.0.0 DOI `10.5281/zenodo.25468032`)
- **PDF artifact:** `quarterquad_1.0.3.pdf` (13 pages, A4 `595.276 x 841.89 pts`, `199273` bytes)
- **PDF SHA-256:** `4640c1bad1b34a14d176826efcb3db90bd5e89a7b38c4b6bc2531ac2688a4622`
- **Candidate build engine:** `pdflatex` (`pdfTeX-1.40.24`, TeX Live 2022/Debian)
- **Candidate build scope:** Full manuscript compilation from `main.tex` and `fig_quarterquad.pdf` in the extracted top folder (2 independent 3-pass builds with `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`; `PDF_DET_MATCH=True`, `CLEAN_LOG_HITS=0`).
- **Revision basis:** Post-release review version bump to `1.0.3` (above public `1.0.2`) and scope phrasing alignment in `main.tex`.
- **Verifier (`verify_quarterquad.py`, SHA-256 `31143c9aa3c3d153793e75c47476ae2949f00acefc1ef7d18e42bf6b07ab1990`):**
  - `python3 -I -S -B -W error verify_quarterquad.py`: exit `0`, 34/34 semigroups verified.
  - `python3 -O -I -S -B -W error verify_quarterquad.py`: exit `0`, byte-identical stdout.
  - `python3 -I -S -B -W error verify_quarterquad.py --negative`: exit `2`, 5/5 negative-control traps triggered.
  - `python3 -I -S -B -W error verify_quarterquad.py --full`: exit `0`, 85/85 semigroups verified.
  - AST audit: `0` float literals, `0` float calls, `0` `assert` statements.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25872508
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file quarterquad_1.0.3.pdf was typeset again with its DOI: 199273 bytes, SHA-256 4640c1bad1b34a14d176826efcb3db90bd5e89a7b38c4b6bc2531ac2688a4622. SHA256SUMS lists the deposited bytes.
