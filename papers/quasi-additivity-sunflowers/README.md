# Sunflower-free bounds and sharp quasi-additivity from higher-layer vanishing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-30 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25776630](https://doi.org/10.5281/zenodo.25776630) · [All versions: 10.5281/zenodo.25732603](https://doi.org/10.5281/zenodo.25732603) · [Zenodo record](https://zenodo.org/records/25776630)

**Keywords:** quasi-additivity, sunflower bounds, asymptotic subrank, Strassen support functional, finite-field multilinear forms, exact integer certificates, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Costa and Della Fiore (Sunflowers and Friends: New Bounds via Quasi-Additivity, arXiv:2612.41326v1), we prove four results on asymmetric quasi-additivity of Strassen’s upper support functional Φ, k-sunflower-free set systems, and the Strassen support functional F(Γ) for ternary codes. First, for every k ≥ 3 and 2 ≤ r ≤ k − 1 over a field of positive characteristic dividing C(k − 1, r − 1), we establish a unified (k, r) Pareto quasi-additivity inequality Φ(T) ≥ αΦ(T_(U)) + β_(k, r)(α)Φ(T_(W)) (α ∈ (0, 1]) under upper-interior vanishing r ≤ h ≤ k − 1. Setting r = k − 1 recovers Costa and Della Fiore’s Theorem 3.1 (γ_(k)); setting r = 2 (under the stronger 2 ≤ h ≤ k − 1 vanishing of their Lemma 3.2(i) and char 𝔽 ∣ (k − 1)) attains γ_k,2 = _k = 1 - (2)/(ek^2) + o(k^-2), which is sharp for the Lemma 3.2 forms for all k ≥ 3 and strictly exceeds γ_k ∼ (k)/(k) for every k ≥ 4 (γ₃ = ρ₃ already holds in Costa and Della Fiore). For unrestricted k-sunflower-free families with k ≥ 4 the coefficient γ_(k) cannot be replaced by ρ_(k): the family 2^([2]) is k-sunflower-free and has 4 > 1 + ((1 + ρ_(k))² − 1)/ρ_(k) = 3 + ρ_(k) members. The optimal coefficient is not determined here. Second, we derive the exact closed-form symmetric constant c_(k, 2) > ρ_(k) at α = β for r = 2. Third, we show gcd (k − 1, C(k − 1, r − 1)) ≥ 2 universally for all k ≥ 3 and 2 ≤ r ≤ k − 1, yielding prime-characteristic bounds for k-sunflower-free families avoiding cored (r + 1)-sunflowers (at r = 2, collapsing the prefactor 1/γ_(k) ∼ k/ln k to 1/ρ_(k) → 1). Fourth, we give a short analytic uniqueness proof (exhaustively cross-checked for size exactly 5 across all 440 canonicalized, 22,680 unreduced generic-full-flattening-rank supports in {0, 1, 2}³, with sizes ≤ 4 handled analytically) that, among supports of size ≤ 5 with full generic flattening rank (3, 3, 3), Costa and Della Fiore’s Case-I support uniquely achieves the global minimum F(Γ_(I)) = B = 2.6834463985… below 2√(2).

Open question. Unrestricted k-sunflower-free families (k ≥ 4). Theorem (in the paper) attains γ_(k, 2) = ρ_(k) under Lemma 3.2(i) vanishing (2 ≤ h ≤ k − 1); Theorem (in the paper) applies to families avoiding cored (r + 1)-sunflowers. Without such a restriction γ_(k) cannot be replaced by ρ_(k): for k ≥ 4 the family ℱ = 2^([2]) is k-sunflower-free, and any γ with |ℱ| ≤ 1 + ((1 + ρ_(k))² − 1)/γ satisfies γ ≤ ρ_(k)(ρ_(k) + 2)/3 < ρ_(k). Determine the largest γ ≥ γ_(k) for which |ℱ| ≤ 1 + ((1 + ρ_(k))^(n) − 1)/γ …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_quasi-additivity-sunflowers.pdf |  | `ceed593d45ee4977ebebfd03af3d8857811321f01c6d5a118a0ae51bd61017bd` | [Zenodo](https://zenodo.org/records/25776630/files/Jung_2026_quasi-additivity-sunflowers.pdf?download=1) |
| quasi-additivity-sunflowers-reproduction-1.0.7.zip |  | `08b0c04925af83391de906dc6ccc479019a43de3fd349f0e2e070d363c710480` | [Zenodo](https://zenodo.org/records/25776630/files/quasi-additivity-sunflowers-reproduction-1.0.7.zip?download=1) |

## Machine check before release

- `quasi_additivity_sunflowers_certificates.lean`: `'CostaDellaFiore261241326.t16_near_miss_amgm_sharpness' does not depend on any axioms`
- `verify_quasi_additivity_sunflowers_c99.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `search_tight_supports_ge6.py` (-ISB, -ISBO): `TIGHT_GE6_PASS total=2279737 ge6=2203569 ge6_full=25704 sizes={6: 4131, 7: 8181, 8: 8100, 9: 4185, 10: 1026, 11: 81} tig`
- `verify_quasi_additivity_sunflowers.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25776630](https://doi.org/10.5281/zenodo.25776630) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25774005](https://doi.org/10.5281/zenodo.25774005) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25768705](https://doi.org/10.5281/zenodo.25768705) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25757445](https://doi.org/10.5281/zenodo.25757445) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25741931](https://doi.org/10.5281/zenodo.25741931) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25736868](https://doi.org/10.5281/zenodo.25736868) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25732604](https://doi.org/10.5281/zenodo.25732604) |

## Cite

```bibtex
@misc{jung25732603,
  author = {Jung, Henry Chan},
  title = {Sunflower-free bounds and sharp quasi-additivity from higher-layer vanishing},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25776630}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
