# Sampling from an unknown biased generator with Byzantine peers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25826203](https://doi.org/10.5281/zenodo.25826203) · [All versions: 10.5281/zenodo.25820275](https://doi.org/10.5281/zenodo.25820275) · [Zenodo record](https://zenodo.org/records/25826203)

**Keywords:** unknown set sampling, biased oracle, Byzantine fault-tolerant peer sampling, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Romaric Duvignau (Sampling from an Unknown Uniform Generator, arXiv:2612.39867v1, December 2026) studies exact simulation using a uniform opaque-set oracle over an unknown finite set V (|V| = n) and local fair bits. Section 6 of that preprint contains no numbered open problems; its final two paragraphs pose two unnumbered future-research directions relaxing the uniform-oracle hypothesis to biased samplers over an unknown set V and to practical Byzantine Fault-Tolerant (BFT) peer samplers. Separating those relaxed models from the uniform-oracle baseline, this paper gives quantitative answers in both directions. First, for any static unknown distribution μ on V (allowing μ_(v) = 0), Sim-Duplicate-Subset yields an exact product-Bernoulli subset law ⨂_(v ∈ V)Bern(μ_(v)) with bias-invariant mean 1, variance 1−∥μ∥₂², and expected draws d(μ)=1+∑_m=1^n(2^m)/(m+1)e_m(μ), strictly smaller than d(U_(V)) whenever μ ≠ U_(V) (n ≥ 2). Second, for Duvignau’s multi-pass Improved-Bink executed verbatim with biased oracle draws, mean invariance 𝔼_(μ)[|U|] = 2 persists universally at k = 2, yet pairwise independence fails (explicit witnesses for n = 3, 4) and mean invariance breaks at k = 3 (𝔼_(μ)[|U|] = 13777777/4573800 > 3 for n = 4, μ = (1/2, 1/4, 1/6, 1/12)). Third, for any ε ∈ (0, 1) and no known upper bound on n, any almost-surely halting algorithm exact over all TV(μ, U_(V)) ≤ ε must output a constant law for all n ≥ N₀(ε):= max (1, ⌈1/ε⌉ − 1). Fourth, in a static practical BFT peer sampler with h honest nodes and Byzantine draw mass β ∈ (0, 1) split as β, the honest marginal is independent of Byzantine contamination and satisfies TV(P_(hon), P_(ideal)) = (1 − (1 − β)/h)^(h) − (1 − 1/h)^(h) ≤ β, while both contamination probability and expected draws obey universal antipodal sandwiches between concentrated 1-ID and uniform-B allocations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_biased-oracle-simulation-multi-pass-breakdown.pdf |  | `c86bdbd48801d45d10df6b405c8efdfcdbd49e284d06a9b96358af6f56415f8d` | [Zenodo](https://zenodo.org/records/25826203/files/Jung_2026_biased-oracle-simulation-multi-pass-breakdown.pdf?download=1) |
| biased-oracle-simulation-multi-pass-breakdown-reproduction-1.0.1.zip |  | `de3dbbc49db3b43cd0f9e6e4d1ce722694fe274738e396768b4701033ed44705` | [Zenodo](https://zenodo.org/records/25826203/files/biased-oracle-simulation-multi-pass-breakdown-reproduction-1.0.1.zip?download=1) |

## Machine check before release

- `verify_duvignau_2612_39867_biased_bft_sampling.c` (-O0, -O3): `BIASED_BFT_DUVIGNAU_2612_39867_PASS_ALL`
- `verify_duvignau_2612_39867_biased_bft_sampling.lean`: `'DuvignauBiasedBFT.thm16_bft_exact_profiles' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_duvignau_2612_39867_biased_bft_sampling.py` (-ISB, -ISBO): `BIASED_BFT_DUVIGNAU_2612_39867_PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25826203](https://doi.org/10.5281/zenodo.25826203) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820276](https://doi.org/10.5281/zenodo.25820276) |

## Cite

```bibtex
@misc{jung25820275,
  author = {Jung, Henry Chan},
  title = {Sampling from an unknown biased generator with Byzantine peers},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826203}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
