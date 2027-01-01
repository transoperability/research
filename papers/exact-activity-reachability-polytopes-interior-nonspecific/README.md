# Exact Activity-Reachability Polytopes, Interior Nonspecific Optima, Singleton Cut Certificates, and Iso-Affinity Error Floors for the Coupled Reversible Hopfield–Ninio Kinetic Proofreading Network

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25634768](https://doi.org/10.5281/zenodo.25634768) · [All versions: 10.5281/zenodo.25607079](https://doi.org/10.5281/zenodo.25607079) · [Zenodo record](https://zenodo.org/records/25634768)

**Keywords:** Kinetic Proofreading, Chemical Reaction Networks, Mutual Linearity, Iso-Affinity Error Floor, Hopfield-Ninio Network, B2AGI, Transoperability, Theory of Transoperability, ToT, Hopfield--Ninio Network

## Abstract

We construct and completely solve an explicit 5-complex coupled reversible Hopfield–Ninio kinetic proofreading enzymatic network (V = {E, EC, EC^(*), ED, ED^(*)}, deficiency δ = 0, single linkage class ℓ = 1) under bounded bidirectional activation-rate controls, under modeling assumptions w₁ = w₂ = w, [C] = [D], symmetric discrimination, and reverse discard re-entry γ > 0. We establish four exact theorems with explicit rational witnesses. First (Theorem 1), under independent nondegenerate activation controls on the cognate and non-cognate NTP-hydrolysis edges, the stationary complex-activity polytope 𝒫 ⊂ Δ₄ has exact affine dimension r = 2, satisfies two rate-independent branch flux-balance invariants, and maps projectively to the exact closed rectangle [u_(1, min), u_(1, max)] × [u_(2, min), u_(2, max)] in (u₁, u₂) = (p₂/p₀, p₄/p₀); consequently, 12 of the 16 rate-box corners collapse into edges or the interior, leaving a 4-vertex convex quadrilateral, and measuring only the two product-formation fluxes (J_(P, C), J_(P, D)) uniquely reconstructs all five hidden enzyme occupancies. Second (Theorem 2), while independent control attains its minimum error fraction f_(indep, min) at a rate-box corner, enforcing Hopfield’s biochemical nonspecificity constraint (m₁⁺ = m₂⁺ = m⁺, m₁⁻ = m₂⁻ = m⁻) breaks corner optimality whenever reverse discard γ > 0: the error fraction is strictly increasing in m⁻ and admits a unique strictly positive interior optimum m_(*)⁺ > 0 solving an exact quadratic with rational witness m_(*)⁺ = 43/20, f_(nonspec, min) = 49/256 (at c = 21/20) and exact AM–GM floor f_min = (1/γ_0)[(1+√(γ_0λ))/(√(γ_0)+√(λ))]^2 in the boundary limit c → 0⁺. Third (Theorem 3), the family of 30 nontrivial vertex-cut inequalities collapses to exactly two singleton cuts S = {2} and S = {4}, certifying unattainable ideal-Hopfield states (witnessed by p_(bad) = (16, 16, 48, 13, 3)/96 with f_(bad) = 1/16). Fourth (Theorem 4), we prove an exact sign identity linking f(m⁺, m⁻) − f₀ to 1 − Γ across all positive rates and derive the exact closed-form iso-affinity error floor f_(min)(Γ) at any fixed fuel driving Γ > 1 (verified at Γ = 12/5, f_(min)(12/5) = 25/121).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-activity-reachability-polytopes-interior-nonspecific.pdf](Jung_2026_exact-activity-reachability-polytopes-interior-nonspecific.pdf) | 129,178 | `cdfb8b27db6f08938415495639d8fba304943547afbfbe364051326c95b3ebf2` | [Zenodo](https://zenodo.org/records/25634768/files/Jung_2026_exact-activity-reachability-polytopes-interior-nonspecific.pdf?download=1) |
| exact-activity-reachability-polytopes-interior-nonspecific-reproduction-1.0.2.zip | 143,377 | `22552170620c6831b88822b9c60d035f4f6c7454ad1c66ca2b61ffbcef4ab2f9` | [Zenodo](https://zenodo.org/records/25634768/files/exact-activity-reachability-polytopes-interior-nonspecific-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hopfield_proofreading.py` (-ISB, -ISBO): `ALL 4 GATES PASSED: HOPFIELD-NINIO CONTROL-BOX PROOFREADING VERIFIED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25634768](https://doi.org/10.5281/zenodo.25634768) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25607080](https://doi.org/10.5281/zenodo.25607080) |

## Cite

```bibtex
@misc{jung25607079,
  author = {Jung, Henry Chan},
  title = {Exact Activity-Reachability Polytopes, Interior Nonspecific Optima, Singleton Cut Certificates, and Iso-Affinity Error Floors for the Coupled Reversible Hopfield–Ninio Kinetic Proofreading Network},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25634768}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
