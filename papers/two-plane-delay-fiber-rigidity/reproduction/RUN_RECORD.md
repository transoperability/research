# Run Record (1.0.3)

- **Version:** 1.0.3 (December 2026; post-release review revision of Version 1.0.2, `doi:10.5281/zenodo.25614281`; concept: `doi:10.5281/zenodo.25527905`)
- **Engine:** 3-pass `pdflatex` (`Producer: pdfTeX-1.40.24`, `CreationDate: Fri Dec 25 00:31:52 2026 UTC`, A4, 9 pages, 336181 bytes, 0 warnings, 0 overfull/underfull hboxes)
- **Candidate PDF SHA-256:** `58a1e4db1a7fe9953df38ffc26f7811575d3cf6537f1a1230ab0f5da1038e4da`
- **Python:** Standard-library only (`fractions`, `math`, `sys`), zero floats, zero file writes, zero `assert` statements, zero dynamic execution or OS imports. Verifier `verification/verify_delay_fiber_rigidity.py` is byte-identical to Versions 1.0.1 and 1.0.2 (`sha256: ee1a3f2ca008b0f11678d5d655f79a4f9c1fd8eb582ef3189a276e067ff9bea6`).

## Commands Executed

1. `python3 -I -S -B -W error verification/verify_delay_fiber_rigidity.py` -> exit `0`, empty stderr.
2. `python3 -O -I -S -B -W error verification/verify_delay_fiber_rigidity.py` -> exit `0`, empty stderr, byte-identical stdout to step 1:
   - Summary line: `DELAY_FIBER_RIGIDITY_VERIFIED_OK degree=9 simple_poles=8 distinct_crit_vals=16 neg_controls=4/4`
   - Output SHA-256: `8b16eb51d0cdfb207e45e3f14906d790d109311058b073fd1b1d6f33470b4de7`
3. `python3 -I -S -B -W error verification/verify_delay_fiber_rigidity.py --negative` -> exit `2`, empty stderr (`NEGATIVE_MODE_REJECTED: common-pole scaling a = -1 is a root of unity`).
4. `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (3 passes in isolated build directory) -> `paper/main.pdf` (9 pages, A4, 336181 bytes, 0 warnings, 0 overfull/underfull hboxes; key pages rendered via `pdftoppm` and visually inspected).
5. Clean-room archive replay: single top-level directory `two-plane-delay-fiber-rigidity-1.0.3/`, `zipfile.ZipFile.testzip() is None`, `sha256sum -c SHA256SUMS.txt` (7/7 OK), and `cmp -s` confirming standalone PDF is byte-identical to `paper/main.pdf`.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25649403
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
