# Strict contraction of lag asymmetry under Ornstein--Uhlenbeck driving in linear systems

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, Ornstein--Uhlenbeck noise, lag covariance, time-reversal asymmetry, skew contraction  
Revision 1.0.2 of Zenodo record doi:10.5281/zenodo.24975810

## Contents
- `paper/main.pdf` — manuscript (Version 1.0.2).
- `paper/main.tex` — LaTeX source.
- `certificates/psyche_ou_derivation.md` and `certificates/psyche_ou_derivation_v2.md` — mode-pair derivation notes.
- `verification/verify_psyche_colored_ou.py` and `verification/verify_psyche_colored_ou_v2.py` — 16-node Lyapunov, matrix-exponential quadrature, and SymPy verification.
- `verification/verify_skew_contraction.py` — pure-rational `fractions.Fraction` verification of scalar odd-extended contraction (135 adjacent comparisons, 60 zero-skew controls, 12 mode-pair rational identity checks).
- `witnesses/psyche_lyapunov_n16.json` — recorded 16-vertex witness values.

## Replay
Use Python 3 with NumPy 2 or later, SciPy and SymPy. Run the numerical and symbolic checks with assertions enabled. The rational check uses only the standard library.
- `sha256sum -c SHA256SUMS`
- `python3 -I -B verification/verify_skew_contraction.py`
- `python3 -I verification/verify_psyche_colored_ou_v2.py`

This archive accompanies version 1.0.2 of the paper, https://doi.org/10.5281/zenodo.25208015.
