# Run Record

## Environment & Compilation
- Date: 2026-12-26
- LaTeX: 3-pass `pdflatex` on `paper/main.tex` (exit 0; 3 pages A4; 0 warnings, 0 overfull boxes, 0 undefined references).
- PDF metadata verified with `pdfinfo`: title, author (`Henry Chan Jung`), and topical keywords populated.

## Verification Execution
- `python3 -I -B verification/verify.py` -> exit `0`, `CHECKS=273`, `FAILURES=0`
- `python3 -I -B -O verification/verify.py` -> exit `0`, `CHECKS=273`, `FAILURES=0` (byte-identical stdout to non-`-O` mode)
- `python3 -I -B verification/verify.py --negative` -> exit `1`, `FAIL K2_IND 4 2 5 6`, `CHECKS=273`, `FAILURES=1`
- `python3 -I -B verification/verify.py --bogus` -> exit `2`, `USAGE_ERROR: unknown argument ['--bogus']`
- Stdout SHA-256 (normal and `-O`): `41e68696eb32140df8eb2d152afd8719f88ea31f889d9b049b35973381d28bb4`
- `verification/verify.py` SHA-256: `1769f76449821c3f051633f165619437fd8963343c8a0dc816bf804f412db055`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25650594
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
