# Changelog

## 1.0.0 (2026-12-16)
- Corrected explicit evaluation in Proposition 3(2) from `-4/29` to `-2/29`.

## 1.0.0-rc1
- Relaxed the unit-cube solid assumption ($h = 1$, $g = 0$) of the baseline Magic Photo Cube model (`doi:10.5281/zenodo.25079031`) to symmetrically shrunk cubes of half-width $h = 1 - g \in (0, 1]$ on the same piano-hinge skeleton.
- Proved universal zero-clearance rigidity: $G_{\mathrm{all}}(h) = G_{\mathrm{all}}(1)$ (24 poses, 128 directed edges, 672 passing parallel-cut tuples) and 1,356 passing non-parallel two-line cut tuples are invariant on $h \in (0, 1]$, while 0/32 parallel and 0/124 non-parallel collisions are rescued.
- Classified all 80 parallel and 320 non-parallel coincident cube pairs into three irreducible quadratics ($1 - 6t - t^2$, $1 - 2t - t^2$, $3 - 2t - 3t^2$) and four signature classes.
- Added pure standard-library exact rational verifier `evidence/verify.py` with dual-mode (`-I -B` vs `-I -B -O`) parity, 3 positive controls, 3 negative controls, and 2 sharpness controls.
