# Sharp Decoupling Threshold and Exact Product-Grid Apery Bijection for Arbitrary Coprime Pairs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25603731](https://doi.org/10.5281/zenodo.25603731) · [All versions: 10.5281/zenodo.25420761](https://doi.org/10.5281/zenodo.25420761) · [Zenodo record](https://zenodo.org/records/25603731)

**Keywords:** Frobenius problem, Apery set, optimality gap, product grids, sharp threshold, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

In multi-representation Apéry envelope minimization for a numerical semigroup S = ⟨a₀, …, a_(k − 1)⟩ with fixed pivot p ∈ {0, …, k − 1}, the forced coordinatewise lower bound satisfies M_(lb)^((p)) ≤ M_(env)^((p, *)) with optimality gap gap^((p)) = M_(env)^((p, *)) − M_(lb)^((p)) ≥ 0. Previous work completely determined the base optimality gap gap_(a, b)(x) of ⟨x, a, b⟩ at pivot p = 0 for all coprime 2 ≤ a < b and all integers x ∈ ℤ_(≥ 2) {a, b}, but lifted this law to product grids {a, b} × {x, y} only under the restrictive assumption x, y ≥ ab. Here we establish an exact structural bijection: writing {a, b} = {u, v} with pivot generator a₀ = ux, whenever y ≥ (u − 1)v + 1 the map (c₁, z) ↦ c₁vx + yz is a representation-preserving bijection from {0, …, u − 1} × Ap(⟨x, u, v⟩; x) onto Ap(⟨ux, vx, uy, vy⟩; ux). Consequently, gap(ux) = y ⋅ gap_(u, v)(x) holds unconditionally for all x ≥ 2, removing the x ≥ ab requirement entirely and lowering the y-threshold from ab to ab − v + 1. We prove that this threshold is sharp for representation preservation: at y = (u − 1)v, whenever x ∈ ⟨u, v⟩ with gcd (x, y) = 1, the element w = xy ∈ Ap(S; ux) admits both pure-layer factorizations, defeating the decoupled representation structure of(2). Because (0, x) lies outside the restricted Apéry-product domain {0, …, u − 1} × Ap(⟨x, u, v⟩; x), this collision does not refute injectivity on that restricted domain, and inferring a gap change requires a separate argument. As a universal-in-x gap law, however, the threshold y ≥ (u − 1)v + 1 is likewise sharp: at y = (u − 1)v and x = u (coprime to y), the witness w = u(u − 1)v forces gap(u²) > 0 = y ⋅ gap_(u, v)(u), even though individual values such as (u, v, x, y) = (2, 5, 3, 5) still satisfy the factorization. A strict pure-integer dual-mode verifier checks 32 boundary bijections, 12 sub-ab and above-ab product-grid factorizations, the full 9-point (2, 3) transition profile, 8 exact sharpness collisions, and all 8 orientations at x = u, y = (u − 1)v (yielding gap = uv > 0) with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-decoupling-threshold-exact-product-grid-reproduction-1.0.3.zip |  | `bbb4d27a15f4d0772640529bbdc5ac591fd9d0bd0e7a85644168717a2be43ba9` | [Zenodo](https://zenodo.org/records/25603731/files/sharp-decoupling-threshold-exact-product-grid-reproduction-1.0.3.zip?download=1) |
| Jung_2026_sharp-decoupling-threshold-exact-product-grid.pdf |  | `3aeeb1463eb548ac9cb11cf2f11e3d223a10be62e7eea65f84fc04e414ed4ea2` | [Zenodo](https://zenodo.org/records/25603731/files/Jung_2026_sharp-decoupling-threshold-exact-product-grid.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq41.py` (-ISB, -ISBO): `SUMMARY PASSED=9 FAILED=0 BIJ_CHECKS=32 FIG1_PTS=9 GRID_CASES=12 COLL_CHECKS=8 XU_CHECKS=8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25603731](https://doi.org/10.5281/zenodo.25603731) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553430](https://doi.org/10.5281/zenodo.25553430) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25467593](https://doi.org/10.5281/zenodo.25467593) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25420762](https://doi.org/10.5281/zenodo.25420762) |

## Cite

```bibtex
@misc{jung25420761,
  author = {Jung, Henry Chan},
  title = {Sharp Decoupling Threshold and Exact Product-Grid Apery Bijection for Arbitrary Coprime Pairs},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25603731}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
