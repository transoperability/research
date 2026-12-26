# Run Record (1.0.1)

- Date: 2026-12-23
- Verification script: `verification/verify_release.py`
- Python version tested: CPython 3.11.2 (compatible with CPython >= 3.9; uses `bin(x).count("1")` instead of `int.bit_count()`)
- Modes tested: `python3 -I -S -B -W error` and `python3 -I -S -B -O -W error`
- Exit status: `0` in both modes, zero warnings/stderr, identical stdout (`diff=0`)
- Output:
  `RELEASE_REPLAY_PASS checks=10 fails=0 n_le_7_hits=0 n8_witness=ok n16_k5=2 n16_k7=5 n15_hits=0 n21_classes=[3, 9, 33, 94, 244, 496, 858, 1226, 1464] n21_total=4427 n21_hits=0`
- LaTeX build: 3-pass `pdflatex` on `paper/main.tex`, 3 pages A4 (595.276 x 841.89 pts), zero overfull boxes, zero warnings on final pass.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25548640
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
