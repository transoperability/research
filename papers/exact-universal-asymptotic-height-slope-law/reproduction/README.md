# The Exact Universal Asymptotic Height-Slope Law gcd(p)/P, the 1/3-to-1/2 Dichotomy, and Zero-Exception Half-Sum Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0 (December 2026)  
**DOI placeholder:** `doi:10.5281/zenodo.25466953`

## Contents
- `main.pdf` — Compiled 7-page A4 manuscript.
- `main.tex` — LaTeX source for `main.pdf`.
- `fig_exact_slope.pdf` — Vector Figure 1 (asymptotic slope dichotomy and diagonal strict-floor cushion).
- `verify_exact_slope.py` — Pure-rational Python standard-library verifier (`fractions.Fraction` and `sys` only; zero floating-point arithmetic, zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `RUN_RECORD.txt` — Exact dual-mode verification log and negative-control transcript.
- `SHA256SUMS.txt` — SHA-256 checksums for all bundle files.

## Reproducing the Exact Rational Verification
```bash
python3 -I -S -B verify_exact_slope.py
python3 -I -S -B -O verify_exact_slope.py
python3 -I -S -B verify_exact_slope.py --negative
```
- Both normal (`-I -S -B`) and optimized (`-I -S -B -O`) modes produce byte-identical stdout and exit with code `0`, independently auditing **806** exact full-rank certificates and **97** exact `det D(g') = 4g'` determinant identities.
- `--negative` executes the Case-2 non-coprime falsification control `(p; q) = (2, 4; 2, 7)` at `(u; v) = (5, 2; 2, 2)` (10 orbits, `col1_zero=True`, `rank=3 < 4`) and exits with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466953
