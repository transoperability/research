# Run Record — Version 1.0.4

- **Date**: 2026-12-25
- **Revision**: `1.0.4` (post-release review revision of `1.0.3`)
- **Concept DOI (all versions)**: `10.5281/zenodo.25446146`
- **Previous version (1.0.3)**: `10.5281/zenodo.25615265`
- **Earlier versions**: `1.0.2` (`10.5281/zenodo.25546571`), `1.0.1` (`10.5281/zenodo.25510603`), `1.0.0` (`10.5281/zenodo.25446147`)
- **Unchanged figure**: `fig_crtbox_frob.pdf` (41,128 bytes, SHA-256 `89baede3fe4735a649e6fba42fe8ebd921b272eb4ea1cfae5936613fea8c0c8b`)
- **Typesetting**: 3-pass `pdflatex -interaction=nonstopmode -halt-on-error -jobname=crtbox_frob_boundary_1.0.4 main.tex` (`pdfTeX-1.40.24`) -> exit `0`, `8/8 pp. A4`, `488,859` bytes, SHA-256 `01160374d4185b23c1e358de2d1b1d54d2e79d437eab637a1f03607a46e69c51`, zero errors, zero warnings, zero overfull/underfull boxes; visual inspection completed on pages 1, 5, 6, 7, and 8.
- **Verifier**: `verify_crtbox_frob.py` (26,980 bytes, SHA-256 `e5b2fe982286baf3e8a7f54b55574cee0e0c97f64a0ddfe2718e07dfc1e8eb17`; pure stdlib `fractions` and `sys`, zero floats, zero asserts; extended Suite 3 with non-CI strict-excess triples `(4, 15, 25)` and `(5, 18, 24)` and their exact $H_a(V)$ curves).
- **Dual-Mode & Negative Verification**:
  - `python3 -I -S -B -W error verify_crtbox_frob.py` -> exit `0`, empty stderr
  - `python3 -O -I -S -B -W error verify_crtbox_frob.py` -> exit `0`, empty stderr, byte-identical stdout (SHA-256 `c6078097b88453a2d5b1e644f32151751bf32a8aa9c1a4e8718058e48a2b73f4`, `ALL 5 SUITES PASSED (0 floats, 0 asserts, exact integer/rational verification).`)
  - `python3 -I -S -B -W error verify_crtbox_frob.py --negative` -> exit `2` (`Negative sentinel triggered as expected: Q=85 is extinct in V=(4,5,5)`)
- **Manifest**: `SHA256SUMS.txt` verified via `sha256sum -c SHA256SUMS.txt` (all files OK).

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25650131
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
