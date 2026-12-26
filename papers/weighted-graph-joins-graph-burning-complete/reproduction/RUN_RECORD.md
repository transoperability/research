# Run Record

## Environment & Compilation
- Date: 2026-12-26
- LaTeX: 3-pass `pdflatex` on `paper/main.tex` (exit 0; 3 pages A4; 0 warnings, 0 overfull boxes, 0 undefined references).
- PDF metadata verified with `pdfinfo`: title, author (`Henry Chan Jung`), and topical keywords populated.

## Verification Execution
- `python3 -I -B verification/verify.py` -> exit `0`, `CHECKS=384`, `FAILURES=0`
- `python3 -I -B -O verification/verify.py` -> exit `0`, `CHECKS=384`, `FAILURES=0` (byte-identical stdout to non-`-O` mode)
- `python3 -I -B verification/verify.py --negative` -> exit `1`, `FAIL E_3 E_4 4 5 6`, `CHECKS=384`, `FAILURES=1`
- `python3 -I -B verification/verify.py --bogus` -> exit `2`, `USAGE_ERROR: unknown argument ['--bogus']`
- Stdout SHA-256 (normal and `-O`): `bec22e25eee99f7a3b2f855785f606fe711087442c315f79a232289873b8e387`
- `verification/verify.py` SHA-256: `82ba3c4ce0b0734477795c882235f14b75b0d227f636c53b7cdfebffcb20de2e`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25650634
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
