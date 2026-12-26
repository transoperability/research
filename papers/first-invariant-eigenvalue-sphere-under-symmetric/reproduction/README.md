# The First Invariant Eigenvalue of a Sphere Under Symmetric, Alternating, and Classical Weyl Groups

Version: 1.0.0
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.pdf` and `paper/main.tex` — full manuscript (8 pages A4) proving $\lambda_1^G(S^{n-1}) \le 4(n+2)$ for all $A_d$ (unique exception: the two icosahedral representations of $A_5$ on $\mathbb{R}^3$, $\lambda_1 = 42$), all $S_d$ ($d < 10$, completing Mendes and Tran `arXiv:2612.39568v1` Theorem B), and all classical Weyl groups $B_d$ and $D_d$, together with sharpness and the single-orbit spherical design corollary.
- `scripts/independent_check.py` — standard-library exact rational/integer verifier of record (`python3 -I -B scripts/independent_check.py 13 8`; prints `ALL CHECKS PASS`).
- `lean/ArithmeticLemmas.lean` — Lean 4 file covering the integer identities and inequalities only (representations, characters, and spherical averages are not formalized; not compiled in this environment because the Lean 4 CLI is unavailable).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducing Verification
```bash
python3 -I -B scripts/independent_check.py 13 8
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641868
