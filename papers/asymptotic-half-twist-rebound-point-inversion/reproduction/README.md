# Half-Twist Rebound and Three Certified Point-Inversion Witnesses at wz,base=10^7 in C12 Large-Grid 3D Morse Perfection (v1.0.3)

- Concept DOI: `https://doi.org/10.5281/zenodo.25509341`
- Previous public version (1.0.2): `https://doi.org/10.5281/zenodo.25615240`
- Previous public version (1.0.1): `https://doi.org/10.5281/zenodo.25546445`
- Previous public version (1.0.0): `https://doi.org/10.5281/zenodo.25509342`
- Scope: Three large perturbed grids `(6,4), (7,3), (7,4)` on $C_{12}$ mapping tori ($873$ nonconstant modes) at `wz_base = 10000000`, certifying 23 refined witness eigenvectors (scale `10^30`) under the corrected homogeneous Davis-Kahan inequality and pure-integer scaled $LDL^\top$ Neumann/Weyl inertia brackets. No exhaustive upper-bound certificate is provided.

## Reproduction
```sh
sha256sum -c SHA256SUMS
python3 -I -S -B -W error evidence/verify.py
python3 -O -I -S -B -W error evidence/verify.py
python3 -I -S -B -W error evidence/verify.py --negative
```
Expected: exit `0`, `0` stderr bytes, `0`-byte diff between standard and `-O` modes, `WITNESS_SHA16=a9fcd5af0816ffe6`, `OVERALL=PASS`. The `--negative` mode catches `3/3` witness/bracket mutations and exits `1`; unknown flags exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25624855
