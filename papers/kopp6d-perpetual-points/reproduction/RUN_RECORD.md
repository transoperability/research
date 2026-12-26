# Run Record (Version 1.0.0)

- **LaTeX build:** 3-pass `pdflatex` in isolated build directory; 0 warnings, 0 overfull/underfull hboxes.
- **Python verifier (`verification/verify_kopp6d_perpetual_points.py`):**
  - `python3 -I -S -B -W error`: exit `0`, empty stderr, stdout:
    `KOPP6D_VERIFIER_PASS struct=26 sos_grid=150 ivt_roots=(k20_a10:4->8pts,k5_a10:4->8pts,k20_a15:2->4pts)`
  - `python3 -O -I -S -B -W error`: exit `0`, empty stderr, byte-identical stdout.
  - `--negative`: exit `2`, empty stderr, stdout:
    `NEGATIVE_REJECTED: below a=1/4 at (a=1/10, v=1/20) P1=-82951/3200000 < 0 and R_hi(5/2; 1/10, 20) < 0`
- **Archive & Checksums:** `sha256sum -c SHA256SUMS.txt` (`8/8 OK`), single top-level directory `kopp6d-perpetual-points-1.0.0/`, `zipfile.testzip() is None`, archived `paper/main.pdf` byte-identical to standalone PDF.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25554940
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
