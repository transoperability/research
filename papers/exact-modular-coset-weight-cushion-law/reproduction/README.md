# The Exact Modular-Coset Weight-Cushion Law, Single-Lift Full-Rank Realizability, and Zero-Exception Strict-Floor Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0 (December 2026)  
**DOI placeholder:** `doi:10.5281/zenodo.25466884`

## Contents
- `main.pdf` — Compiled 6-page A4 manuscript.
- `main.tex` — LaTeX source for `main.pdf`.
- `fig_diag_floor.pdf` — Vector Figure 1 (modular-coset mean bound and 520 certified strict-floor heights).
- `verify_diag_floor.py` — Pure-rational Python standard-library verifier (`fractions.Fraction` and `sys` only; zero floating-point arithmetic, zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `RUN_RECORD.txt` — Exact dual-mode verification log and negative-control transcript.
- `SHA256SUMS.txt` — SHA-256 checksums for all bundle files.

## Reproducing the Exact Rational Verification
```bash
python3 -I -S -B verify_diag_floor.py
python3 -I -S -B -O verify_diag_floor.py
python3 -I -S -B verify_diag_floor.py --negative
```
- Both normal (`-I -S -B`) and optimized (`-I -S -B -O`) modes produce byte-identical stdout and exit with code `0`, independently auditing **48** exact modular-coset identities and **520** exact full-rank certificates (`501` single-lift + `19` all-composite minimal-Bezout, `0` exceptions).
- `--negative` executes the Case-B modular-collision falsification control `(p; q) = (6, 6; 3, 10)` at `(u; v) = (3, 3; 2, 3)` (`92` orbits, `col3_zero=True`, `rank=3 < 4`) and exits with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466884
