# Verification & Build Run Record

- Date: 2026-12-18 (UTC)
- Python: 3.11.2 (`python3 -I -B` and `python3 -I -B -O`)
- `verify_k3_no_trisecant.py`:
  - `SUITE1_TRIPLES=320`
  - `TOTAL_EXACT_CHECKS=1847`
  - `VERIFY_STATUS=PASS`
  - `rc1=0`, `rc2=0`, `diff=0`, `err1=0B`, `err2=0B`
  - `stdout_sha256=2b552f220dd2beb13d7f3d1860a4cb0eea763b0229be901d1a225462f60c5f6d`
  - Negative controls: `neg1 rc=1`, `neg2 rc=1`, `neg3 rc=1`
- PDF build: 2-pass `pdflatex` (`rc=0`, 0 errors, 0 warnings, 0 overfull boxes), 5 pp. A4, visually inspected pages 1–5 (`pdftoppm`).
- Scope: external release held under `EXTERNAL_RELEASE: candidate at submission (released as 1.0.0)` pending independent review.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25404987
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
