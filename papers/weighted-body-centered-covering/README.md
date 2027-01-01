# Covering Radius of a Body-Centred Lattice in a Diagonal Metric

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2026-12-27 · Preprint · 17 pages

[Version DOI: 10.5281/zenodo.25670281](https://doi.org/10.5281/zenodo.25670281) · [All versions: 10.5281/zenodo.24869722](https://doi.org/10.5281/zenodo.24869722) · [Zenodo record](https://zenodo.org/records/25670281) · [한국어](README_KO.md)

**Keywords:** lattice covering, diagonal metrics, deep holes, subset sum, weighted lp metric, B2AGI, Transoperability, Theory of Transoperability, ToT, weighted $\ell_p$ metric

## Abstract

For D_n^*= Z^n∪(Z^n+121) with positive diagonal metric w = (w₁, …, w_(n)) and W = ∑_(i)w_(i), every folded deep hole lies on a cube edge of [0,12]^n cut by ∑_i=1^n w_i t_i=W/2, and R²(w) = W/8 − min d(w_(i) − d)/(4w_(i)). By coordinate complementation, the minimum penalty along e_(i) occurs at the largest subset sum s ≤ W/2 of the other n − 1 weights, though the globally optimal coordinate need not minimize d. Attaining W/8 is weakly NP-complete even when max_(i)w_(i)/min_(i)w_(i) ≤ c for any fixed c > 1, while dynamic programming with single-factor unrolling yields an O(n²/ϵ) FPTAS. A dominant weight w_(n) ≥ W/2 collapses the radius to W²/(16w_(n)), and for all n ≥ 2, R²(w) ≥ W/8 − w_(max)/16 > W/16. Replacing ℓ₂ by any weighted ℓ_(p) norm (p ≥ 1) reveals a phase transition at p = 1: R₁(w) = W/4 across the full equal-distance hyperplane, whereas for every p > 1 the strictly convex reparametrization u_(i) = t_(i)^(p) − (1 − t_(i))^(p) forces every folded deep hole onto a one-dimensional cube edge under the same condition 0 ≤ d ≤ w_(i). For the non-dominant regime (w_(max) ≤ W/2), we further establish the sharp tight lower bound R²(w) ≥ 5W/48 for every n ≥ 2, with equality if and only if n = 3 and w₁ = w₂ = w₃, and prove that the infimum 5W/48 remains tight for every n ≥ 4 via w^((ϵ)) = (ϵ, …, ϵ, 1, 1, 1). Finally, we extend the strict lower bound and dominant-weight collapse to every weighted ℓ_(p) norm (p > 1) and establish two-sided ℓ_(p)–ℓ_(q) comparison laws for 1 ≤ p < q. Exact rational replay verifies all bounds, 1,144 convexity triples, 686 cubic-norm grid checks, 417 non-dominant sharp-bound instances, 1,820 ℓ_(p) lower-bound instances, 256 ℓ_(p) dominant-weight instances, 25 ℓ_(p)–ℓ_(q) comparison pairs, 20 asymptotic non-dominant instances, 1,668 ℓ_(p) non-dominant sharp-bound instances, 60 ℓ_(p) boundary checks, and 80 asymptotic ℓ_(p) non-dominant instances. Extending and Proposition to all p > 1, we prove via a single-threshold w_(*) = W/4 + r/2 argument that every non-dominant weight vector (w_(max) ≤ W/2, n ≥ 2) satisfies R_(p)^(p)(w) ≥ (2^(−p) + 4^(−p))W/3, with equality if and only if n = 3 and w₁ = w₂ = w₃, and that this constant remains the tight infimum for every n ≥ 4. Completing the exponent spectrum, we prove that for every 0 < p < 1 and every w ∈ ℝ_(> 0)^(n), the ℓ_(p) covering radius collapses to R_(p)^(p)(w) = 2^(−2p)W with the cube centre 121 as the unique folded deep hole, extending the ℓ_(p)–ℓ_(q) comparison laws to all 0 < p < q < ∞. For every p > 1, we further establish strict coordinate-wise monotonicity, sharp 2^(−p)-Lipschitz continuity of R_(p)^(p)(w) in ℓ₁(w), weak NP-completeness for bounded weight ratios, and an O(2^(p)n²/ϵ + nlog (1/ϵ)) FPTAS, backed by 1,984 sub-unit grid checks, 12 sub-unit comparison pairs, 120 monotonicity checks, 123 Lipschitz checks, 9 asymptotic sharpness checks, 30 ℓ_(p) FPTAS checks, and 2 negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_weighted-body-centered-covering.pdf](Jung_2026_weighted-body-centered-covering.pdf) | 213,286 | `63832f26c49810177d8443dcccdd630ce9e949da6f92f10c7b0af65406a62775` | [Zenodo](https://zenodo.org/records/25670281/files/Jung_2026_weighted-body-centered-covering.pdf?download=1) |
| weighted-body-centered-covering-reproduction-1.0.10.zip | 247,481 | `99d1996944d493a731dd2f2edd4d4d0d6fd141e0d70ec806d12fd4d972c3a975` | [Zenodo](https://zenodo.org/records/25670281/files/weighted-body-centered-covering-reproduction-1.0.10.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `all three paper examples and all four folded deep holes of (5,6,6,10,10) passed`
- `verify_dominant_and_strict_lb.py` (-ISB, -ISBO): `DOMINANT_AND_STRICT_LB_PASS fails=0 strict_lb_checked=455 dominant_checked=72 dominant_strict_unique=43 asymptotic_check`
- `verify_lp_comparison_and_nondom_inf.py` (-ISB, -ISBO): `LP_COMPARISON_AND_NONDOM_INF_PASS lp_strict_lb=1820 lp_dominant=256 lp_dom_unique=152 lp_lq_pairs=25 nondom_inf_instance`
- `verify_lp_covering.py` (-ISB, -ISBO): `LP_COVERING_PASS phi_triples=1144 l1_instances=6 p3_grid_points=686 witnesses=3/3`
- `verify_lp_sharp_nondom.py` (-ISB, -ISBO): `LP_SHARP_NONDOM_PASS total=1668 eq_3=24 strict=1644 boundary=60 inf_lp=80 exact_p3=1 neg_controls=8`
- `verify_lp_trichotomy_and_fptas.py` (-ISB, -ISBO): `LP_TRICHOTOMY_AND_FPTAS_PASS sub_pts=1984 sub_pairs=12 mono=120 lip=123 sharp=9 fptas=30 neg_controls=2`
- `verify_sharp_nondom.py` (-ISB, -ISBO): `SHARP_NONDOM_PASS nondom=417 eq_3=6 strict=411 boundary=15 neg_controls=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2026-12-27 | [10.5281/zenodo.25670281](https://doi.org/10.5281/zenodo.25670281) |

## Cite

```bibtex
@misc{jung24869722,
  author = {Jung, Henry Chan},
  title = {Covering Radius of a Body-Centred Lattice in a Diagonal Metric},
  year = {2026},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25670281}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
