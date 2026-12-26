# Run Record

- Date: 2026-12-26
- Package version: `1.0.1`
- Witness file: `witnesses/c12_quartet_threshold_1e8_witnesses.json` (18,302 B, SHA-256 prefix `44da6108060e6812`)
- Dual-mode verification:
  - `python3 -I -S -B -W error evidence/verify.py` -> exit `0`, stderr `0` bytes
  - `python3 -I -S -B -O -W error evidence/verify.py` -> exit `0`, stderr `0` bytes
  - Stdout diff: `0` bytes
  - `python3 -I -S -B -W error evidence/verify.py --bogus` -> exit `2` (`usage: verify.py`)
- Key lines:
  - `AST_SELF_AUDIT=PASS viols=[]`
  - `WITNESS_SHA16=44da6108060e6812`
  - All 8 witnesses: `res_lt_1e-3=True`, `dk_margin_ok=True`, `status=PASS` (`margin_sq_floor` minimum `8`, maximum `133133`)
  - `NEGATIVE_CONTROLS=PASS dmin_const=0 neg_at_7277559=9`
  - `SUMMARY passed=8 total=8`
  - `OVERALL=PASS`
- Typesetting: 3-pass `pdflatex` (`T1`/`lmodern`), A4.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25641058
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
