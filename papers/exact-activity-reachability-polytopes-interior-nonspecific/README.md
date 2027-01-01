# Exact Activity-Reachability Polytopes, Interior Nonspecific Optima, Singleton Cut Certificates, and Iso-Affinity Error Floors for the Coupled Reversible Hopfield–Ninio Kinetic Proofreading Network

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25733017](https://doi.org/10.5281/zenodo.25733017) · [All versions: 10.5281/zenodo.25607079](https://doi.org/10.5281/zenodo.25607079) · [Zenodo record](https://zenodo.org/records/25733017)

**Keywords:** Kinetic Proofreading, Chemical Reaction Networks, Mutual Linearity, Iso-Affinity Error Floor, Hopfield-Ninio Network, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We construct and completely solve an explicit 5-complex coupled reversible Hopfield–Ninio kinetic proofreading enzymatic network (V = {E, EC, EC^(*), ED, ED^(*)}, deficiency δ = 0, single linkage class ℓ = 1) under bounded bidirectional activation-rate controls, under modeling assumptions w₁ = w₂ = w, [C] = [D], symmetric discrimination, and reverse discard re-entry γ > 0. We establish four exact theorems with explicit rational witnesses. First (Theorem 1), under independent nondegenerate activation controls on the cognate and non-cognate NTP-hydrolysis edges, the stationary complex-activity polytope 𝒫 ⊂ Δ₄ has exact affine dimension r = 2, satisfies two rate-independent branch flux-balance invariants, and maps projectively to the exact closed rectangle [u_(1, min), u_(1, max)] × [u_(2, min), u_(2, max)] in (u₁, u₂) = (p₂/p₀, p₄/p₀); consequently, when a_(i) < b_(i) and c_(i) < d_(i) for both i, 12 of the 16 labeled rate-box corners collapse into edges or the interior (8 onto edges, 4 into the interior; if exactly one side of one box degenerates, 8 labeled corners coincide with vertices and 8 lie on edges; if one side of each box degenerates, all 16 coincide with the four vertices), leaving a 4-vertex convex quadrilateral, and measuring only the two product-formation fluxes (J_(P, C), J_(P, D)) uniquely reconstructs all five hidden enzyme occupancies. Second (Theorem 2), while independent control attains its minimum error fraction f_(indep, min) at a rate-box corner, enforcing Hopfield’s biochemical nonspecificity constraint (m₁⁺ = m₂⁺ = m⁺, m₁⁻ = m₂⁻ = m⁻) breaks corner optimality whenever reverse discard γ > 0 and the unconstrained minimizer lies inside the rate box: the error fraction is strictly increasing in m⁻ and admits a unique strictly positive interior optimum m_(*)⁺ > 0 solving an exact quadratic with rational witness m_(*)⁺ = 43/20, f_(nonspec, min) = 49/256 (at c = 21/20) and exact AM–GM floor f_min = (1/γ_0)[(1+√(γ_0λ))/(√(γ_0)+√(λ))]^2 in the boundary limit c → 0⁺. Third (Theorem 3), the family of 30 nontrivial vertex-cut inequalities collapses to exactly two singleton cuts S = {2} and S = {4}, certifying unattainable ideal-Hopfield states (witnessed by p_(bad) = (16, 16, 48, 13, 3)/96 with f_(bad) = 1/16). Fourth (Theorem 4), we prove an exact sign identity linking f(m⁺, m⁻) − f₀ to 1 − Γ across all positive rates and derive the exact closed-form optimizer pair (m_(*)⁺(Γ), m_(*)⁻(Γ)) and iso-affinity error floor f_(min)(Γ) at any fixed fuel driving Γ > 1 (verified at Γ = 12/5, f_(min)(12/5) = 25/121).

Open question. Under a third proofreading activation step (multistage Hopfield–Ninio network), does the reachable complex-activity set remain a projective box image, and how does the number of surviving singleton cuts scale with the number of stages?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-activity-reachability-polytopes-interior-nonspecific.pdf |  | `ffe804e39ff0c9adb1fb37003c9d71778617484df9f895001694e5f6cc8134af` | [Zenodo](https://zenodo.org/records/25733017/files/Jung_2026_exact-activity-reachability-polytopes-interior-nonspecific.pdf?download=1) |
| exact-activity-reachability-polytopes-interior-nonspecific-reproduction-1.0.5.zip |  | `3230ba1eeaa0eb0c2f02bfea47fc01f8e4b640777d7dbbbd57318c880ffd94eb` | [Zenodo](https://zenodo.org/records/25733017/files/exact-activity-reachability-polytopes-interior-nonspecific-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hopfield_proofreading.py` (-ISB, -ISBO): `ALL 4 GATES PASSED: HOPFIELD-NINIO CONTROL-BOX PROOFREADING VERIFIED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25733017](https://doi.org/10.5281/zenodo.25733017) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25721765](https://doi.org/10.5281/zenodo.25721765) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25657432](https://doi.org/10.5281/zenodo.25657432) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25634768](https://doi.org/10.5281/zenodo.25634768) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25607080](https://doi.org/10.5281/zenodo.25607080) |

## Cite

```bibtex
@misc{jung25607079,
  author = {Jung, Henry Chan},
  title = {Exact Activity-Reachability Polytopes, Interior Nonspecific Optima, Singleton Cut Certificates, and Iso-Affinity Error Floors for the Coupled Reversible Hopfield–Ninio Kinetic Proofreading Network},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25733017}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
