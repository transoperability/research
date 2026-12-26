# Run Record — Version 1.0.4

- **Date**: December 2026
- **Previous version**: `doi:10.5281/zenodo.25548405` (v1.0.3; concept: `doi:10.5281/zenodo.25066068`), updated following post-release review.
- **Verifier**: `verification/verify_multiplane_mixed_volume.py` (stdlib only; AST audit: 0 floats, 0 `float()` calls, 0 `assert`).
  - `python3 -I -S -B -W error verification/verify_multiplane_mixed_volume.py` -> exit `0`, empty stderr.
  - `python3 -O -I -S -B -W error verification/verify_multiplane_mixed_volume.py` -> exit `0`, empty stderr, byte-identical stdout (SHA-256 `0e06a67d9dfbd0ab6e89de64814a8a8d510c6b9a499b797ad5bbc48ad31a7bba`).
  - Output token: `MULTIPLANE_MIXED_VOLUME_REPLAY_PASS passed=12 failures=0 negative_control=3/3`.
  - `python3 -I -S -B -W error verification/verify_multiplane_mixed_volume.py --negative` -> exit `2` (`NEGATIVE_MODE_FAIL: expected deliberate mismatch caught (exact Perry(1,1)=8 != 10)`).
  - `python3 -I -S -B -W error verification/verify_multiplane_mixed_volume.py --help` -> exit `0`.
- **LaTeX build & visual inspection**:
  - `pdflatex -interaction=nonstopmode -halt-on-error paper/main.tex` (3 passes) -> exit `0`, 0 warnings, 0 errors, 0 overfull/underfull hboxes, 7 pages, `PAGE1_DECEMBER_2026_COUNT=1`.
  - Visual inspection via `pdftoppm` confirmed clean title/DOI block (p. 1), Table 1 with Besevic 29/145 rows (p. 6), and complete 8-entry References (p. 7).

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25648414
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
