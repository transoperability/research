# RUN_RECORD — Version 1.0.3 (22 December 2026)

Revision scope: post-release review fixes to Version 1.0.2 (`doi:10.5281/zenodo.25510807`).

## Dual-mode exact-rational verification
- Environment: `Python 3.11.2` (stdlib only)
- `python3 -I -B verification/verify_release.py`: exit 0
- `python3 -I -B -O verification/verify_release.py`: exit 0
- `DIFF_BYTES=0`
- Output:
  `UNIMODAL_EXPECTILE_GENMEAN_PASS u_ab=70337/157640@3721733/6077065 u_0b=21/100@13755739/21665522 phi_0b=7909783/146148900 u_a1=3/4@1273/1328 l_ab=1009/2140@28864/41357 emin_refl=1/4@55/1328 sym_phi_gap=5/936 neg_ctrl=3/3`
- `verification/verify_release.py` SHA-256: `331419293dfc9384d070719822db77dfefa5cb35d9f49ba0cd397b443b1d2b2e` (byte-identical to Version 1.0.2)

## PDF build
- `paper/main.pdf`: 4 pages A4, `380438` bytes, SHA-256 `390e8ea3c8b7a753d3c2c971debfd7453f578a257d2e6def64878d8a42f5ad49`
- Engine: 3-pass `pdflatex` (`lmodern`, `T1`), 0 errors, 0 undefined references.
- Hygiene scan: 0 leaks.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25546615
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
