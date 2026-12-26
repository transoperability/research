# Small cyclic Ramsey numbers for nested matchings and monotone paths

Release version: `1.0.4` (23 December 2026)  
Previous public version DOI: `doi:10.5281/zenodo.25311857` (https://doi.org/10.5281/zenodo.25311857)  
Prior record (v1.0.1): `doi:10.5281/zenodo.24984930` (https://doi.org/10.5281/zenodo.24984930)

## Contents

- `paper/main.tex`, `paper/main.pdf`: Manuscript proving $R_{\mathrm{cyc}}(\mathrm{NM}_4, \mathrm{MP}_\ell) = \ell + 1$ ($\ell \ge 3$) and giving a direct proof of $R_{\mathrm{cyc}}(\mathrm{NM}_{2k}, \mathrm{MP}_3) = 2k + (k \bmod 2)$ ($k \ge 1$), plus exhaustive finite checks covering all seven pairs in Table 1 ($k=2, \ell=3..7$ and $\ell=3, k=1..3$).
- `verification/CyclicRamseyNmMp.lean`, `verification/lean_scope.md`: Lean 4 kernel checks for boundary-edge disjointness and arithmetic lemmas (unchanged from v1.0.1).
- `verification/verify_cyclic_ramsey_nm_mp_20261203.py`: Exhaustive Python 3 standard-library verifier (`checks=182`, `fails=0`, $k=2, \ell=3..6$ and $\ell=3, k=1..3$).
- `verification/verify_cyclic_ramsey_nm_mp_v2.py`: Extended Python 3 verifier (`checks=74`, `fails=0`, `star_subsets_N4_12=153`, $k=2, \ell=3..7$ and $\ell=3, k=1..3$).
- `witnesses/ramsey_witnesses.json`: Recorded thresholds and lower-bound coloring test ranges.
- `DISCOVERY.md`, `RUN_RECORD.md`, `CHANGELOG.md`, `SHA256SUMS`: Reproducibility and integrity records.

## Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_cyclic_ramsey_nm_mp_20261203.py
python3 -I -S -B -O -W error verification/verify_cyclic_ramsey_nm_mp_20261203.py
python3 -I -S -B -W error verification/verify_cyclic_ramsey_nm_mp_v2.py
python3 -I -S -B -O -W error verification/verify_cyclic_ramsey_nm_mp_v2.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25548745
