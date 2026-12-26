# Clean-Room Verification Record

- Target: Asynchronous Timing Invariance and Codimension-One Topological Collision Barriers in the Magic Photo Cube (1.0.0)
- Verifier: `evidence/verify.py` (pure Python stdlib, `int` and `Fraction`, zero floats, zero divisions, zero assertions)
- Dual-mode replay: `/usr/bin/python3 -I -B evidence/verify.py` vs `/usr/bin/python3 -I -B -O evidence/verify.py` -> 0-byte diff, exit 0
- Expected output:
  `ASYNC_BARRIER_PASS poses=24 par_fail=32 nonpar_fail=124 diag_par_2_4=28/4 diag_nonpar_2_4=106/18 twoline_seq=32/32 false_grid=32/32 failures=0`
- Typesetting: 3-pass `pdflatex`, 3 pages US Letter (612 x 792 pts), 0 warnings, 0 overfull/underfull boxes, 0 nonzero `/Border` link annotations.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25621110
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
