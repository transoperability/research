# Mean--MAD--Variance Tail Probability Envelopes on the Line, Bounded-Support Attainment, and the Factor-of-Two Unimodality Sharpening

Reproduction package version `1.0.7` (26 December 2026).
Concept DOI: https://doi.org/10.5281/zenodo.25639364
Previous public versions: v1.0.3 (`10.5281/zenodo.25639365`), v1.0.4 (`10.5281/zenodo.25642005`), v1.0.5 (`10.5281/zenodo.25643833`), v1.0.6 (`10.5281/zenodo.25645409`)
Author portals: https://b2agi.com/ · https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`: LaTeX manuscript with the exact rational witness table inlined.
- `paper/main.pdf`: Compiled 4-page A4 manuscript PDF.
- `paper/fig1_tail_envelopes.pdf`: Two-panel analytical comparison figure.
- `verification/verify_release.py`: Read-only, standard-library-only dual-mode (`--mode=self`, `--mode=paper`, `--negative`) exact `fractions.Fraction` verifier.
- `raw/generate_assets.py`: Archived figure/table generator script (provenance only; do not run `--mode=paper` over shipped files).
- `CHANGELOG.md`: Release revision history with grep-verified metadata checks.
- `CITATION.cff`: Citation metadata (no own-version DOI line).
- `SHA256SUMS`: Cryptographic checksums for all release files.

## Verification
```bash
python3 -I -S -B -W error verification/verify_release.py --mode=self
python3 -I -S -B -W error verification/verify_release.py --mode=paper
python3 -I -S -B -W error verification/verify_release.py --negative   # expected exit code 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650868
