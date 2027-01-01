# Exact Linear Shifted-Grünbaum Inequality and Sharp Centroid Bounds for Localization

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-30 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25782085](https://doi.org/10.5281/zenodo.25782085) · [All versions: 10.5281/zenodo.25746621](https://doi.org/10.5281/zenodo.25746621) · [Zenodo record](https://zenodo.org/records/25782085)

**Keywords:** convex optimization, linear minimization oracle, shifted Grünbaum inequality, localization methods, centroid, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Halbey, Welzel, and Pokutta (arXiv:2612.41315v1) introduced Primal-Directional Localization (PDL), minimizing a Lipschitz convex function over a compact convex set C ⊂ ℝ^(d) using O(dlog (2dDG/ε)) feasible first-order calls and O(d²log (2d)log (2dDG/ε)) exact linear minimization oracle calls, while permitting any center of halfspace depth at least β. When the center routine returns the exact centroid z with Grünbaum depth β_(d) = (d/(d + 1))^(d), we establish an exact linear shifted-Grünbaum inequality with factor β_(d)(1 − (d + 1)α) for all α ∈ [0, 1/(d + 1)], sharp on asymmetric double cones. This sharpens the exact-centroid PDL shift tolerance from β_(d)/(2d²) to 1/(2(d + 1)), the width retention from β_(d)/d to 1/(d + 1), the polar scaling radius of Lemma 11 from 1 + d/β_(d) to d + 1 (restoring both width and margin constraints), and the exact-archive homothety parameter of Lemma 12 from α/4 to α/(2(1 + α)), yielding τ_(sharp) = 1/(4d + 6). We also prove the un-linearized width bound 1 − (1 − β)^(1/d) for generic depth-β centers and, for every 0 < c < d + 1, construct a d-simplex base-frustum witness and a finite archive (depending on c) for which the scalar potential V_(t) = vol (Q_(t)) jumps by more than c^(d) on a single centroid cut (matching the upper bound (d + 1)^(d) as a supremum; the bound is attained for d = 1, while for d ≥ 2 this base-frustum construction stays strictly below it). Every exact-centroid tightening carries the same excluded-internal-computation caveat as Theorem 5 of arXiv:2612.41315v1: exact centroid computation is #P-hard in variable dimension.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-linear-shifted-gr-nbaum-inequality-reproduction-1.0.5.zip |  | `4f76e59c5c31c675515a7c37547ae6d19e126ab2ff8c6f3a74a5959608f2a285` | [Zenodo](https://zenodo.org/records/25782085/files/exact-linear-shifted-gr-nbaum-inequality-reproduction-1.0.5.zip?download=1) |
| Jung_2026_exact-linear-shifted-gr-nbaum-inequality.pdf |  | `83a00108ad63777497dfcad2174814c306d67f67da8eae759f9795982317b0b1` | [Zenodo](https://zenodo.org/records/25782085/files/Jung_2026_exact-linear-shifted-gr-nbaum-inequality.pdf?download=1) |

## Machine check before release

- `verify_shifted_grunbaum.py` (-ISB, -ISBO): `ALL_CHECKS_PASS=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25782085](https://doi.org/10.5281/zenodo.25782085) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25776990](https://doi.org/10.5281/zenodo.25776990) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25773577](https://doi.org/10.5281/zenodo.25773577) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25768631](https://doi.org/10.5281/zenodo.25768631) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25754691](https://doi.org/10.5281/zenodo.25754691) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25746622](https://doi.org/10.5281/zenodo.25746622) |

## Cite

```bibtex
@misc{jung25746621,
  author = {Jung, Henry Chan},
  title = {Exact Linear Shifted-Grünbaum Inequality and Sharp Centroid Bounds for Localization},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25782085}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
