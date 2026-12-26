# Run Record (1.0.4)

- **Version:** `1.0.4` (December 2026; post-release review revision of Version `1.0.3`, `doi:10.5281/zenodo.25615304`; concept `doi:10.5281/zenodo.25472791`)
- **Engine:** 3-pass `pdflatex` (`Producer: pdfTeX-1.40.24`, `CreationDate: Fri Dec 25 00:51:46 2026 UTC`, A4, 11 pages, 523520 bytes, 0 warnings, 0 overfull/underfull hboxes)
- **Candidate PDF SHA-256:** `e41bd6a6c1eb0e77d396d4100e082476dac8468e5c04f9a4a560552d042719b5`
- **Python:** Standard-library only (`fractions`, `sys`), zero floats, zero file writes, zero `assert` statements, zero dynamic execution or OS imports.
- **Verifier SHA-256:** `b6f3cd7107ca51a917e938f9b806190eb31bf0c04bd3c168a3194372396332da` (`verify_univonethird.py`, expanded with Check 6 even-core `s = 2..5` and Check 7 Section 6 sporadic examples `d = 3..6`).

## Commands Executed

1. `python3 -I -S -B -W error verify_univonethird.py` -> exit `0`, empty stderr, `VERIFICATION COMPLETE: defects=0`.
2. `python3 -O -I -S -B -W error verify_univonethird.py` -> exit `0`, empty stderr, byte-identical stdout to step 1 (stdout SHA-256 `25f89c60701dd107fd32ddfe37c30068e5ddb645ca136b344a10b5f81246c93b`).
3. `python3 -I -S -B -W error verify_univonethird.py --full` -> exit `0`, empty stderr, `VERIFICATION COMPLETE: defects=0`.
4. `python3 -I -S -B -W error verify_univonethird.py --negative` -> exit `2`, empty stderr, `NEGATIVE SUMMARY: 4/4 traps triggered`.
5. `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (3 passes in isolated build directory) -> `univonethird_1.0.4.pdf` (11 pages, A4, 523520 bytes, 0 warnings, 0 overfull/underfull hboxes; key pages rendered via `pdftoppm` and visually inspected).
6. Clean-room archive replay: single top-level directory `univonethird_1.0.4/`, `zipfile.ZipFile.testzip() is None`, `sha256sum -c SHA256SUMS.txt` (9/9 OK), and `cmp -s` confirming standalone PDF is byte-identical to `univonethird_1.0.4/univonethird_1.0.4.pdf`.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25650162
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
