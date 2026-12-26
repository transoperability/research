# Verification & Build Run Record

- Date: 2026-12-18 (UTC)
- Python: 3.11.2 (`python3 -I -B` and `python3 -I -B -O`)
- `verify_odd_cycle_trisecants.py`:
  - `CERTIFIED_W_LO=9500716139077/274877906944`
  - `CERTIFIED_W_HI=19001432278155/549755813888`
  - `PHI_34_2_GT_1=True`, `PHI_35_2_LT_1=True`
  - `TOTAL_EXACT_CHECKS=447`
  - `VERIFY_STATUS=PASS`
  - `rc1=0`, `rc2=0`, `diff=0`, `err1=0B`, `err2=0B`
  - `stdout_sha256=8a4494e842243c2d06b0ab136123e203db3f39fa5b1307290aba706bc4ca9f40`
  - Negative controls: `neg1 rc=1`, `neg2 rc=1`, `neg3 rc=1`
- PDF build: 2-pass `pdflatex` (`rc=0`, 0 errors, 0 warnings, 0 overfull boxes), 4 pp. A4, visually inspected pages 1–4 (`pdftoppm`, 130 DPI).
- Scope: external release held under `EXTERNAL_RELEASE: candidate at submission (released as 1.0.0)` pending independent review.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25404835
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
