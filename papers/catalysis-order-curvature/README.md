# First-Order Degeneracy and Second-Order Curvature Inversion for Langmuir–Hinshelwood and Eley–Rideal Surface Catalysis

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25730868](https://doi.org/10.5281/zenodo.25730868) · [All versions: 10.5281/zenodo.25141132](https://doi.org/10.5281/zenodo.25141132) · [Zenodo record](https://zenodo.org/records/25730868)

**Keywords:** Langmuir-Hinshelwood, Eley-Rideal, apparent reaction order, curvature inversion, B2AGI, Transoperability, Theory of Transoperability, ToT, Langmuir--Hinshelwood, Eley--Rideal

## Abstract

Can apparent reaction orders alone distinguish competing surface pathways in bimolecular heterogeneous catalysis? We prove that the answer depends sharply on whether the Eley–Rideal (ER) pathway shares competitive adsorption sites. Under classical non-competitive ER kinetics R_(ER)^(nc)(x, y) = xy/(1 + x), the apparent-order pair lies strictly on (0, 1) × {1}, disjoint from the pure Langmuir–Hinshelwood (LH) open order triangle T_(LH) = {(a, b): a < 1, b < 1, a + b > 0}, where orders invert coverages via θ_(A) = (1 − a)/2, θ_(B) = (1 − b)/2, and θ_(*) = (a + b)/2. Under competitive common-surface LH+ER kinetics R(x, y) = xy(A + Bs)/s² with s = 1 + x + y, however, every mixed parameter set falls inside T_(LH) and shares its exact rate and first-order signature (R, a, b) with a pure-LH twin (for example, x = y = 1, A = 3, B = 1 matches x₀ = y₀ = 1/2, A₀ = 32/3, B₀ = 0 at R = 2/3, a = b = 1/2). We resolve this degeneracy using a single radial curvature observable H = d²ln R(tx, ty)/d(ln t)²|_(t = 1) under common pressure scaling t. The curvature excess G:= H + d(1 − d/2) = q(d − q/2), where d = 2 − a − b, vanishes identically for pure LH (G = 0) and is strictly positive for any mixed pathway (G > 0), uniquely selecting the physical root q = d - √(d^2-2G) to recover (x, y, A, B). We establish the exact observable-only realizability cone 0 ≤ G < G_(max)(d) with piecewise-quadratic ceiling G_(max)(d) = d²/2 for 0 < d ≤ 1 and G_(max)(d) = (2 − d)(3d − 2)/2 for 1 < d < 2, derive closed-form inversion sensitivities ∂q/∂G = 1/(2(p − q)), decompose the full 2 × 2 log-Hessian M = ∇_((ln x, ln y))²ln R via det (M) = −uvdH with two-sided fence −1/2 ≤ H < H_(max)(d) ≤ 1/4, and prove an exact Model II self-inhibition threshold dichotomy (B(1 + y) < A vs. B(1 + y) ≥ A) alongside pure-LH sum-of-squares ceilings, the 8/9 inflection identity, competitive poison conservation, and three-point inversion conditions. Keywords: Langmuir–Hinshelwood, Eley–Rideal, apparent reaction order, curvature inversion, B2AGI, Transoperability, Theory of Transoperability, ToT.

Open question. Continuing Langmuir’s and Hinshelwood’s single-site surface-kinetics framework [cited in the paper], does a single second-order pressure-scaling observable still invert the parameters uniquely under lateral adsorbate interactions (Fowler–Guggenheim coupling) of known strength? Start here. Reproduce the single-site baseline first via python3 -I -B verification/verify_catalysis_order_curvature.py (confirming ALL GATES PASSED: 12/12), starting from the mixed witness (x, y, A, B) = (1, 1, 3, 1) and its pure-LH twin (1/2, 1/2, 32/3, 0).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| catalysis-order-curvature-reproduction-1.0.4.zip |  | `dff132ba8215adeb03d2e6b9b958e3ddc5970e6e988ac77083c22deb76233d89` | [Zenodo](https://zenodo.org/records/25730868/files/catalysis-order-curvature-reproduction-1.0.4.zip?download=1) |
| Jung_2026_catalysis-order-curvature.pdf |  | `4cd2a0d13fcaaa8ebd2f95249ccb0f308eb7c77ffc1409fe5f211e28f1d7bc0a` | [Zenodo](https://zenodo.org/records/25730868/files/Jung_2026_catalysis-order-curvature.pdf?download=1) |

## Machine check before release

- `verify_catalysis_order_curvature.py` (-ISB, -ISBO): `ALL GATES PASSED: 12/12 (twin_cases=324, curvature_cases=9216, recovery_cases=324, cone_cases=432, dichotomy_cases=225, `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25730868](https://doi.org/10.5281/zenodo.25730868) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25725202](https://doi.org/10.5281/zenodo.25725202) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25718356](https://doi.org/10.5281/zenodo.25718356) |
| 1.0.0 | 2026-12-13 | [10.5281/zenodo.25141133](https://doi.org/10.5281/zenodo.25141133) |

## Cite

```bibtex
@misc{jung25141132,
  author = {Jung, Henry Chan},
  title = {First-Order Degeneracy and Second-Order Curvature Inversion for Langmuir–Hinshelwood and Eley–Rideal Surface Catalysis},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25730868}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
