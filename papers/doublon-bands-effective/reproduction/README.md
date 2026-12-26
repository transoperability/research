# Exact Algebraic Check of the Glide-Symmetric Effective Doublon Model

Companion archive for the manuscript:
**Henry Chan Jung**, *Exact Algebraic Check of the Glide-Symmetric Effective Doublon Model: Crossovers, Sylvester Inertia, and Second-Order Boundary Residues* (`doublon-bands-effective-1.0.1.pdf`, Version 1.0.1, December 2026).

Author affiliation: B2AGI · TRANSOPERABILITY (`www.transoperability.com` · `www.transoperability.org`), ORCID `0009-0007-6512-3326`.

## Scope
This archive performs an exact rational verification of the effective four-band doublon model of Peng, Huang, Ke & Lee, *Topological composite doublon bands in a glide-symmetric superlattice*, [arXiv:2612.00781v1](https://arxiv.org/abs/2612.00781) (cond-mat.dis-nn, 1 Dec 2026; Appendix B Eqs. (43)–(45)), crediting the underlying glide-symmetric two-leg SSH bulk dispersion, gap closing at `g = J1 + J2`, and chiral winding to Zhang & Zhou, *Phys. Rev. A* **95**, 061601(R) (2017), [doi:10.1103/PhysRevA.95.061601](https://doi.org/10.1103/PhysRevA.95.061601) ([arXiv:1604.06292](https://arxiv.org/abs/1604.06292)).

- Benchmark parameters only: `U = 30, V = 25, Delta = 5, t1 = -1, t2 = -1/10`.
- `t_c^2 = 388951/2250000` (`0.41577 < t_c < 0.41578`) is the exact value of Eq. (23) in the effective model (full-model value in Peng et al. p. 6 is `0.4127`).
- Finite-chain (`L = 24`) Sylvester inertia counts apply to the tested grid `g in {0, 1/50, 1/20, 1/10, 1/5}` (not uniformly for all `g < g_c`: at `g = 67/1000 < g_c = 101/1500`, the compensated count strictly inside `(-1/3000, 1/3000)` is `0`).
- The 36-state Fock projection is strictly second order (`g -> 2t^2/Delta = 8/125`, matching Peng et al. Sec. IV.2) and leaves edge residues of order `4.35e-4` in both the diagonal entries (`218530051/502835662875`, `8731603/20091301500`) and the boundary spin-exchange entries (`808/1862375 ~ 4.33855e-4`), plus interior diagonal/hopping shifts `1/1349985` and `1/1348500` (`~7.41e-7`).
- `lean/DoublonBands.lean` provides arithmetic checks only (counts `36 = 8+28`, `45197`, and brackets; 4 of 6 theorems use `Classical.choice`).

## Contents
- `doublon-bands-effective-1.0.1.pdf` — compiled manuscript
- `doublon-bands-effective-1.0.1.tex` — LaTeX source
- `code/verify_doublon_bands_a.py` — exact rational verifier A (16/16 PASS)
- `code/verify_doublon_bands_b.py` — exact rational verifier B (8/8 PASS)
- `code/check_independent_doublon_bands.py` — independent checker incl. `L = 24` Sylvester inertia and 36-dim 2nd-order Fock projection with asserted diagonal and off-diagonal residues (9/9 PASS)
- `code/verify_doublon_bands_replay.c` — standalone zero-warning C99 exact integer replay (6/6 PASS, `--mutate 1..4` exit 1)
- `lean/DoublonBands.lean` — pure `Init` Lean 4 (4.35) arithmetic checks (6 theorems, 0 `sorry`)
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — checksums for all archived files

## Reproduction
```bash
python3 code/verify_doublon_bands_a.py
python3 code/verify_doublon_bands_b.py
python3 code/check_independent_doublon_bands.py
gcc -std=c99 -O2 -Wall -Wextra -o /tmp/verify_doublon_bands_replay code/verify_doublon_bands_replay.c
/tmp/verify_doublon_bands_replay
lean lean/DoublonBands.lean   # Lean 4.35 (pure Init, no Mathlib)
sha256sum -c SHA256SUMS
```

Concept DOI: https://doi.org/10.5281/zenodo.25615019 (previous version 1.0.0: https://doi.org/10.5281/zenodo.25615020)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626646
