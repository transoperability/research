# Run Record

## Deterministic Verification
- Command 1: `python3 -I -B verification/verify.py`
- Command 2: `python3 -I -B -O verification/verify.py`
- Result: `ORDER25_ACFU_PASS cyc=23 z25_blk=1500 z25_res=0 z25_part=8640000 z5sq_blk=600 z5sq_nonsub=0 z5sq_part=1454400` (`DIFF=0`)

## Deterministic LaTeX Build
- Command: 3-pass `pdflatex` with `SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1`
- Output: `paper/main.pdf` (2 pages, 0 warnings, 0 overfull hboxes)

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25421517
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
