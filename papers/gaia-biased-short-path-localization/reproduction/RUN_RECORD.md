# Run record — version 1.0.2-rc1, 14 December 2026

Fresh build of `gaia-biased-short-path-localization-1.0.2-rc1` from baseline `1.0.1` (`10.5281/zenodo.24983264`).

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | 0.0 s | 8/8 OK; the file set equals the list |
| C1 python3 -I -B verification/verify_biased_localization_20261202.py | PASS | 0.0 s | GAIA_BIASED_PASS checks=26 fails=0 straight_order=L5_1_720 isotropic_v=1/60 isotropic_4leg=344644/19921875 ceiling=1/24 pythagorean_v=3 four_leg=3 positive_controls=6 negative_controls=5 |
| C2 python3 -I -B -O verification/verify_biased_localization_20261202.py | PASS | 0.0 s | GAIA_BIASED_PASS checks=26 fails=0 straight_order=L5_1_720 isotropic_v=1/60 isotropic_4leg=344644/19921875 ceiling=1/24 pythagorean_v=3 four_leg=3 positive_controls=6 negative_controls=5 |
| pdflatex paper/main.tex (2 passes) | PASS | 1.0 s | 0 warnings, 0 errors |

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25638302
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
