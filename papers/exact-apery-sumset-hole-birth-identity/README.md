# Exact Apery-Sumset Hole-Birth Identity, Non-Monotonicity of Palindromic Syzygy-Box Completeness, and the Permanent Upward-Closure Threshold for Arbitrary Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25454696](https://doi.org/10.5281/zenodo.25454696) · [All versions: 10.5281/zenodo.25454695](https://doi.org/10.5281/zenodo.25454695) · [Zenodo record](https://zenodo.org/records/25454696)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact apery-sumset hole-birth identity, non-monotonicity, palindromic syzygy-box completeness

## Abstract

For a primitive tuple a = (a₀, …, a_(s − 1)) ∈ ℤ_(≥ 1)^(s) (s ≥ 2) generating a numerical semigroup S(a) = ⟨a₀, …, a_(s − 1)⟩ with Frobenius number g_(F)(a), a positive syzygy box B(V)=_i=0^s-11,…,V_i is palindromically complete (V ∈ 𝒞(a)) when its achievable weight set S_(V)(a) coincides with the palindromic intersection 𝒫_(V)(a) = (Σ₁(a) + S(a)) ∩ (Σ_(V)(a) − S(a)). A natural question is whether completeness is monotone under enlarging the box: if V ∈ 𝒞(a), must V + e_(k) ∈ 𝒞(a)? We prove that the answer is no, and we characterize the exact mechanism governing hole birth. Specifically, for every V ∈ 𝒞(a) and every coordinate k ∈ {0, …, s − 1}, the set of newly born holes in B(V + e_(k)) is given identically by the Apéry-sumset fiber ℋ_(V + e_(k))(a) = {Σ₁(a) + w: w ∈ Ap(a, a_(k)), Σ_(V)(a) − Σ₁(a) + a_(k) − w ∈ Ap(a, a_(k))}. Consequently, V + e_(k) ∈ 𝒞(a) if and only if Σ_(V)(a) − Σ₁(a) + a_(k) ∉ Ap(a, a_(k)) + Ap(a, a_(k)). Combining this identity with the Brauer–Shockley formula max Ap(a, a_(k)) = g_(F)(a) + a_(k), we prove that all non-monotonicity is confined to the finite Frobenius window Σ_(V)(a) − Σ₁(a) ≤ 2g_(F)(a) + max_(k)a_(k): every complete box strictly above this threshold is permanently complete (V + ℤ_(≥ 0)^(s) ⊆ 𝒞(a)). Moreover, the threshold is universally sharp: for every coprime pair a = (a₀, a₁) with 2 ≤ a₀ < a₁, the box V^(*) = (a₁ − 1, a₀) ∈ 𝒞(a) attains the exact boundary Σ_(V^(*))(a) − Σ₁(a) = 2g_(F)(a) + a₁ and stepping V^(*) → V^(*) + e₁ births the unique Frobenius–Apéry midpoint hole a₀a₁ + a₁. Finally, we prove a support-incomplete factorization obstruction yielding the universal lower bound V_(k) ≥ c_(k)^(*) (the minimal relation degree of a_(k)) for permanent completeness, explain Pareto frontier splitting into incomparable minimal boxes on 4-generator semigroups such as (6, 7, 8, 9) and (6, 7, 9, 10), and connect re-emerged holes to exact rational Lorentz-lift extinction. All theorems are accompanied by an exact pure-integer and rational Python verifier with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-apery-sumset-hole-birth-identity.pdf |  | `a0bac975735500f0d17540eba162e5e6151540ebf6909a144ead829a97a9ecfd` | [Zenodo](https://zenodo.org/records/25454696/files/Jung_2026_exact-apery-sumset-hole-birth-identity.pdf?download=1) |
| exact-apery-sumset-hole-birth-identity-reproduction-1.0.0.zip |  | `465b8133b0f0e8432b88a085ee6b1fb2f440187006c673942489b1853a3997d9` | [Zenodo](https://zenodo.org/records/25454696/files/exact-apery-sumset-hole-birth-identity-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_paretobox_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_paretobox_frob.py` (-ISB, -ISBO): `ALL 5 SUITES PASSED (0 MISMATCHES, PURE INTEGER/FRACTION).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25454696](https://doi.org/10.5281/zenodo.25454696) |

## Cite

```bibtex
@misc{jung25454695,
  author = {Jung, Henry Chan},
  title = {Exact Apery-Sumset Hole-Birth Identity, Non-Monotonicity of Palindromic Syzygy-Box Completeness, and the Permanent Upward-Closure Threshold for Arbitrary Numerical Semigroups},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25454696}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
