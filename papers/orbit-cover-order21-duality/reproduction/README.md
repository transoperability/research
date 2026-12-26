# Complete non-affine nerve isomorphism classification at order 21 and bipartite-complement duality for primitive orbit covers

Version: `1.0.1` (23 December 2026)  
Previous public version DOI: `doi:10.5281/zenodo.25288712` (https://doi.org/10.5281/zenodo.25288712)  
Baseline Zenodo record: `doi:10.5281/zenodo.24981754` (https://doi.org/10.5281/zenodo.24981754)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript proving bipartite-complement duality (Theorem 1), complete non-existence of affinely inequivalent nerve-isomorphic primitive pairs at $n=21$ across all $1 \le k \le 20$ (Theorem 2, Table 1), and Gram-walk separation at $n=21, k=6$ (Proposition 3), with Section 1 corrected to record $n=8$ as the smallest order admitting such a pair.
- `verification/verify_release.py`: Pure-integer bitmask and backtracking verifier (Python 3.9+ standard library only; uses `bin(x).count("1")`) checking the $n=8$ counterexample witness and $n \le 7$ absence, $n=16$ ($k=5,7$ positive controls), $n=15$ ($k=2..7$ Pálfy consistency), and all $4{,}427$ primitive affine classes at $n=21$ ($k=2..10$).
- `CITATION.cff`, `RUN_RECORD.md`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproducibility
Run with Python 3 standard library only (CPython $\ge 3.9$):
```bash
python3 -I -S -B -W error verification/verify_release.py
python3 -I -S -B -O -W error verification/verify_release.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25548640
