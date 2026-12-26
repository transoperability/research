# Changelog

## Version 1.0.2 (2026-12-26)
- **Metadata & URL alignment**: Added `b2agi.com`, `www.transoperability.com`, and `www.transoperability.org` to the page-1 author block in `paper/paper.tex`; bumped version to `1.0.2` (`December 26, 2026`); pointed previous-version DOI to `10.5281/zenodo.25644273` (v1.0.1) alongside Concept DOI `10.5281/zenodo.25616728` (no unminted self-DOI, no `\nolinkurl`, clean topical `pdfkeywords`). Updated `CITATION.cff` to v1.0.2 with both `.com` and `.org` URLs. Added this `CHANGELOG.md`.
- **Open Question 2 extension**: Added the uncertified floating-point four-mode harmonic plateau reference ($\beta_7 \approx 23.5619449020$, $R_7 \approx 802.6435416232$, plateau $1.0010426533\ldots$, weights $(0.9684457056, 0.0259924092, 0.0043147031, 0.0012471821)$) for extending test `T6`.
- **CLI exit-code unification**: Updated `verification/verify_beam_closures.py` so unrecognized CLI arguments print a usage line and exit with status `2`, matching `verification/check_independent_beam_closures.py`; refreshed `verification/verify_beam_closures.out`.

## Version 1.0.1 (2026-12-26)
- Qualified Lean 4 scope (`#print axioms` present; not compiled in the build sandbox).
- Added explicit rational bound proof for `f(2) < -7964/14175 < 0` and noted Blevins ordering dependency in Table 2 and Table 3 captions.
- Tightened `T4` assertion for `beta_1^4/4` to `(3.090590, 3.090591)`.
- Added three-mode plateau reference in Open Question 2.
