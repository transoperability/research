# Run Record

- Date: 2026-12-22
- Witness file: `witnesses/c12_even_quartet_1e8_witnesses.json` (29,385 B, SHA-256 prefix `89430bfe41a254b6`)
- Dual-mode verification:
  - `python3 -I -B evidence/verify.py` -> exit `0`
  - `python3 -I -B -O evidence/verify.py` -> exit `0`
  - Stdout diff: `0` bytes
- Key lines:
  - `AST_SELF_AUDIT=PASS viols=[]`
  - `NEGATIVE_CONTROLS=PASS dmin_const=0 neg_at_6834956=7`
  - `SUMMARY passed=12 total=12`
  - `OVERALL=PASS`
- Typesetting: 3-pass `pdflatex`, 2/2 pp. A4.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25510277
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
