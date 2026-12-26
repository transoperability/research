# MOD278128389443693511257285776231761-DOCOSIC (1.0.1)

Exact 3-adic docosic closure ($m = 22$) modulo $3^{68} = 278128389443693511257285776231761$ and annihilation of the $k \equiv 1 \pmod{3}$ residual class on the window $0 \le k < 120$ (plus an algebraic proof that the leading mod-3 residual vanishes at $k \equiv 1 \pmod{3}$ for all $k \ge 0$).

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript source and compiled A4 PDF.
- `paper/generate_fig.py`, `paper/fig1_docosic_3p68.pdf`: Figure generation script and output PDF.
- `verification/verify_mod278128389443693511257285776231761_docosic.py`: Standalone read-only pure-stdlib verifier (`fractions`, `sys` only).
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`: Package metadata and checksums.

## Verification
```bash
python3 -I -B verification/verify_mod278128389443693511257285776231761_docosic.py
python3 -I -B -O verification/verify_mod278128389443693511257285776231761_docosic.py
python3 -I -B verification/verify_mod278128389443693511257285776231761_docosic.py --skip-b
python3 -I -B verification/verify_mod278128389443693511257285776231761_docosic.py --negative
sha256sum -c SHA256SUMS
```
Expected: `passed=72 failed=0`, exit code `0`, zero byte difference between normal and `-O` modes.

Concept DOI: https://doi.org/10.5281/zenodo.25541484 (prior version 1.0.0: https://doi.org/10.5281/zenodo.25541485).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615758
