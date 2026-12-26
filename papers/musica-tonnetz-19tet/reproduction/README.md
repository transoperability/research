# The unanchored 32-edge optimum for the 12-TET Tonnetz in cyclic 19_3 configurations

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (`1.0.2`).
- `paper/main.tex` — LaTeX source.
- `raw/musica_classes.log`
- `raw/musica_global_bounds.log`
- `verification/check_class3_optimum.py` — pure-integer cycle-transversal proof of $m(\{0,1,8\})=29$, Proposition 1 isomorphism (9,234 edges), and self-duality (no external dependencies).
- `verification/check_affine_orbits.py` — pure-integer verifier for the `54 + 54 + 18 = 126` affine orbit partition, stabilizers, and 6/8-cycle invariants (no external dependencies).
- `verification/check_musica_classes.py` — NetworkX graph-isomorphism check.
- `verification/check_musica_witness.py` — 32/36 witness check.
- `verification/symmetry_note.md`
- `verification/tonnetz_19tet_pilot.py`
- `verification/tonnetz_all_19_3_check.py`
- `witnesses/class2_32_witness.json`

## Replay

Run from this folder:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/check_musica_witness.py
python3 -I -B verification/check_affine_orbits.py
python3 -I -B -O verification/check_affine_orbits.py
python3 -I -B verification/check_class3_optimum.py
python3 -I -B -O verification/check_class3_optimum.py
```

Optional solver/NetworkX checks (require `networkx` and `ortools`):
- `python3 verification/check_musica_classes.py`
- `python3 verification/tonnetz_all_19_3_check.py`

This archive accompanies version 1.0.2 of the paper, https://doi.org/10.5281/zenodo.25212274.
