# Run Record

- Date: 2026-12-26
- Package version: `1.0.4`
- Witness file: `witnesses/c12_large_grid_wz1e5_witnesses.json` (187,272 B, SHA-256 prefix `936590bab91d677b`, unchanged byte-for-byte from `1.0.3`)
- Verifier script: `evidence/verify.py` — docstring-only update from `1.0.3`; executable AST and logic unchanged.
- Checks executed in `1.0.4` packaging run:
  - `python3 -I -S -B -W error evidence/verify.py --negative` -> exit `0`, stderr `0` B, `mutations=4/4`
  - `python3 -I -S -B -W error evidence/verify.py --bogus` -> exit `2` (`usage: verify.py [--negative]`)
  - 3-pass `pdflatex` (`T1`/`lmodern`), A4
  - Page-1 dynamic pre-Abstract header gate: `PASS`
  - Zero-Leak scan: `PASS`
- Full 34-witness dual-mode replay (`~159s`) was NOT re-executed in this `1.0.4` docstring-only/metadata repair pass; the `1.0.3` run recorded `OVERALL=PASS`, `PROFILE_CHECK=PASS`, `TOTALS untwisted=12 half_twist=14 point_inv=8`, and 0-byte dual-mode diff on identical executable logic and witness JSON.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25641375
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
