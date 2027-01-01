# Odd girth and exact small-board calculations for the torus shuffle

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: torus shuffle, odd girth, spectral gap, total variation mixing, B2AGI, Transoperability, Theory of Transoperability, ToT

- `paper/main.pdf` — the paper (v1.0.2, revision of v1.0.1, doi:10.5281/zenodo.24976455).
- `paper/main.tex` — LaTeX source.
- `certificates/torus_shuffle_proof.md`
- `verification/TorusShuffleMixing.lean`
- `verification/mapping_math_torus_shuffle.md`
- `verification/verify_torus_shuffle_v1.py`
- `verification/verify_odd_girth_equality.py`
- `witnesses/torus_shuffle_witnesses.json`

## Replay

Verify SHA256SUMS from this folder with sha256sum -c SHA256SUMS or shasum -a 256 -c SHA256SUMS.
Use Python 3.12 with NumPy and SciPy for the finite-board program. The odd-return check uses only the standard library. Run without optimization to check assertions. An optimized run compares output only.
The two exact listings printed in the appendices give the integer checks, including the walk counts at size three. The accompanying numerical routine uses floating point for those thresholds.
Run from this folder:

- `python3 -I verification/verify_torus_shuffle_v1.py`
- `python3 -I -B verification/verify_odd_girth_equality.py`
- `python3 -I -B -O verification/verify_odd_girth_equality.py`
- `lean verification/TorusShuffleMixing.lean` (Lean 4.35.0)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25180497
