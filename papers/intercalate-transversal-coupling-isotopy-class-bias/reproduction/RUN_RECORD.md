# Run Record

## Deterministic Verification
- Command 1: `python3 -I -B verification/verify.py`
- Command 2: `python3 -I -B -O verification/verify.py`
- Result: `LATIN_INTERCALATE_PASS n3=2 n4=24 n5=1344 dI4=-2/3 dT4=-2/3 dI5=-75/1001 dT5=225/1001 tv4=1/12 tv5=75/4004` (`DIFF=0`)

## Deterministic LaTeX Build
- Command: 3-pass `pdflatex` with `SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1`
- Output: `paper/main.pdf` (3 pages, 0 warnings, 0 overfull hboxes)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25421462
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
