# The δ = 4 Sum-Free Dichotomy, Universal Forbidden-Band Subspace Rigidity, and Analytic Exclusion of [20,11,≥ 3] and [27,17,≥ 3] from Binary Linear Fixed-Point Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25844895](https://doi.org/10.5281/zenodo.25844895) · [All versions: 10.5281/zenodo.25844894](https://doi.org/10.5281/zenodo.25844894) · [Zenodo record](https://zenodo.org/records/25844895)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, linear fixed-point codes, sum-free dichotomy, forbidden-band subspace rigidity, tail exclusion thresholds

## Abstract

For an odd locality w ≥ 3, every binary linear [n, k, ≥ 3] code C ⊆ 𝔽₂^(n) with redundancy r = n − k and t = A_(w)(C^(⟂)) satisfies the δ-defect involution moment-splitting obstruction for δ ∈ {1, 2, 3}, where sum-freeness of U_(w) forces linear independence of U_(w)⁽⁰⁾ = {u ∈ U_(w): ⟨u, x₀⟩ = 0}. At δ ≥ 4, linear dependencies can appear for the first time. Here we prove that every linear dependence in U_(w) has even length ≥ 4, yielding an exact δ = 4 Sum-Free Dichotomy: U_(w)⁽⁰⁾ is either linearly independent (Type I, N_(k) = C(4, k)2^(r − 5) − 1_(k = 0)) or a single 4-cycle u₁ + u₂ + u₃ + u₄ = 0 (Type II, N₀ = 2^(r − 4) − 1, N₁ = N₃ = 0, N₂ = 6 ⋅ 2^(r − 4), N₄ = 2^(r − 4)); by the same parity law, δ = 5 also admits only two linear types (no 5-cycles exist). Second, we generalize the [16, 8, ≥ 3] rigidity argument into a Universal Forbidden-Band Subspace Rigidity Barrier: whenever δ ∈ {1, …, D} are unconditionally excluded, any surviving δ = 0 configuration (a_(x₀) = t) reflects the forbidden band to {1, …, D} ∪ {t − D, …, t − 1} and must realize |U_(w)^(⟂)| = |{x ∈ 𝔽₂^(r): a_(x) = 0}| = 2^(d), giving an exact integer lower bound S₂^(sub)(r, n, w, t; D). Combining both mechanisms analytically excludes [20, 11, ≥ 3] (A₃(C^(⟂)) ≤ 19 < 20, reducing n₀(r = 9) from 21 to 20), [28, 18, ≥ 3], and [27, 17, ≥ 3] (A₃(C^(⟂)) ≤ 26 < 27, reducing n₀(r = 10) by two full units from 29 to 27), while tightening [18, 9, ≥ 3] (A₃ ≤ 26), [19, 10, ≥ 3] (A₃ ≤ 22), and [20, 10, ≥ 3] (A₃ ≤ 48). All certificates and bounds are verified by a pure-integer, zero-division, argument-free, read-only Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| 4-sum-free-dichotomy-universal-forbidden-reproduction-1.0.0.zip |  | `459a89fdcb88429582875c742cd2f6f0297d35da3f3b96d2afdce04997aabba5` | [Zenodo](https://zenodo.org/records/25844895/files/4-sum-free-dichotomy-universal-forbidden-reproduction-1.0.0.zip?download=1) |
| Jung_2026_4-sum-free-dichotomy-universal-forbidden.pdf |  | `cb1a15f577e36b9175959975ee92be43c6c72fb3c576d536656fa62bdcc8eb68` | [Zenodo](https://zenodo.org/records/25844895/files/Jung_2026_4-sum-free-dichotomy-universal-forbidden.pdf?download=1) |

## Machine check before release

- `verify_delta4_subspace_rigidity.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25844895](https://doi.org/10.5281/zenodo.25844895) |

## Cite

```bibtex
@misc{jung25844894,
  author = {Jung, Henry Chan},
  title = {The δ = 4 Sum-Free Dichotomy, Universal Forbidden-Band Subspace Rigidity, and Analytic Exclusion of [20,11,≥ 3] and [27,17,≥ 3] from Binary Linear Fixed-Point Codes},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25844895}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
