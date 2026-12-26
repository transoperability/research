# Reversal-shift symmetry and palindromic returns for rich-word projections onto even alphabets (1.0.9)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/

- `paper/main.pdf` — the paper (displayed as Version 1.0.9, 26 December 2026).
- `paper/main.tex` — LaTeX source.
- `inputs/REPORT.md`
- `inputs/TARGET_NOTE.md`
- `verification/verify_uniform_0_bispecial_v108.py` — exact integer/Fraction verifier for Theorem `thm:uniform-0-bispecial`.
- `verification/verify_uniform_zerofree_exponent_v107.py` — exact integer/Fraction verifier for Theorem `thm:uniform-zerofree-exponent`.
- `verification/verify_uniform_richness_v106.py` — exact integer verifier for Theorem `thm:uniform-richness` and Corollary `cor:uniform-grich`.
- `verification/verify_uniform_initial_residual_v105.py` — exact integer/Fraction verifier for Theorem `thm:uniform-residual`.
- `verification/verify_rich_even_20261215.py` — core exact integer/Fraction verifier.
- `witnesses/even_projections_d2_to_d20.json`

All five verifiers reject unexpected CLI arguments with exit code `2` and match byte-for-byte between `-I -B` and `-I -B -O`.

## Replay

Check the files with `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`.

Run from this folder:

- `python3 -I -B verification/verify_rich_even_20261215.py`
- `python3 -I -B -O verification/verify_rich_even_20261215.py`
- `python3 -I -B verification/verify_uniform_initial_residual_v105.py`
- `python3 -I -B -O verification/verify_uniform_initial_residual_v105.py`
- `python3 -I -B verification/verify_uniform_richness_v106.py`
- `python3 -I -B -O verification/verify_uniform_richness_v106.py`
- `python3 -I -B verification/verify_uniform_zerofree_exponent_v107.py`
- `python3 -I -B -O verification/verify_uniform_zerofree_exponent_v107.py`
- `python3 -I -B verification/verify_uniform_0_bispecial_v108.py`
- `python3 -I -B -O verification/verify_uniform_0_bispecial_v108.py`

Prior published version (v1.0.8): https://doi.org/10.5281/zenodo.25627005
Concept record: https://doi.org/10.5281/zenodo.24748840

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25640675
