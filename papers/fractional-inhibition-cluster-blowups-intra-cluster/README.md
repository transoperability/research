# Fractional-inhibition cluster blowups, intra-cluster stability thresholds, and split-spectrum obstruction in competitive threshold-linear networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25554684](https://doi.org/10.5281/zenodo.25554684) · [All versions: 10.5281/zenodo.25309392](https://doi.org/10.5281/zenodo.25309392) · [Zenodo record](https://zenodo.org/records/25554684)

**Keywords:** Competitive Threshold-Linear Networks, Fractional Clique Blowup, Routh-Hurwitz Stability, B2AGI, Transoperability, Theory of Transoperability, ToT, Routh--Hurwitz Stability

## Abstract

Prior multi-vertex blowup analyses in competitive threshold-linear networks (CTLNs) restricted every expanded cluster to binary intra-cluster inhibition σ_(j) ∈ {cl, op} (γ_(j) ∈ {0, 1}). Here we drop this binary restriction by introducing continuous real intra-cluster inhibition weights γ_(j) ∈ ℝ (N_(ab) = γ_(j) for distinct a, b ∈ S_(j)) across arbitrary multi-vertex blowups (r, γ) on any directed graph G and on the three six-vertex minimal forbidden motifs M₁, M₂, M₃. First, we prove an exact R × R → n × n spectral factorization in which each cluster S_(j) contributes (z + 1 − βγ_(j))^(r_(j) − 1), yielding the sharp intra-cluster stability threshold γ_(j) < 1/β = 1/(2 + u); γ_(j) > 1/β = 1/(2 + u) gives the positive eigenvalue βγ_(j) − 1 > 0; at γ_(j) = 1/β the eigenvalue is 0 and the blowup is non-hyperbolic, hence not asymptotically stable for any G, u > 0, or t > 0. Second, at the non-source site j = 2 of M₁, M₂, M₃ (r₂ = 2), for (u, t) = (1/100,200), Δ₃(γ₂; 1/100,200) > 0 holds exactly on (ρ₋, ρ₀) ∪ (γ^(*), ∞), where (ρ₋, ρ₀, γ^(*)) = (−699.1146…, −4.215…, 0.355602…) on M₁, M₂ and (−699.1148…, −3.952…, 0.480206…) on M₃ (in particular, on (0, 1/β) one has Δ₃ > 0 exactly for γ₂ ∈ (γ^(*), 1/β), e.g. at γ₂ = 2/5 on M₁, M₂ and γ₂ = 49/100 on M₃), yet suffers a split-spectrum obstruction: Δ₅ stays strictly negative on −699 ≤ γ₂ ≤ 1/2 (indeed on (−699.1146…, 0.637676…) for M₁, M₂ and on (−699.1148…, 0.982796…) for M₃), while γ₂ = 2/3 stabilizes all reduced Hurwitz determinants on M₁, M₂ only by violating the intra-cluster threshold. Third, at the stabilizing source site (M₂, 0) (r₀ = 2), the positivity ceiling u_(ceil) ∈ (3247/10000,203/625) is γ₀-invariant for γ₀ > −1/(2 + u_(ceil)) = −0.4301597…, whereas for γ₀ ∈ (−1/(β(r₀ − 1)), −1/(2 + u_(ceil))) the singular boundary u_(sing)(γ₀) = −1/γ₀ − 2 is the effective ceiling (e.g. 2/49 at γ₀ = −49/100 and 2/9 at γ₀ = −45/100). Point witnesses complementing the algebraic and Sturm proofs are certified by a zero-dependency exact rational Python verifier (evidence/verify.py).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| fractional-inhibition-cluster-blowups-intra-cluster-reproduction-1.0.4.zip | 122,473 | `a8a7250d45d3b799b8965922c4098f66910b473f09e93315105c70816cbaf49c` | [Zenodo](https://zenodo.org/records/25554684/files/fractional-inhibition-cluster-blowups-intra-cluster-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_fractional-inhibition-cluster-blowups-intra-cluster.pdf](Jung_2026_fractional-inhibition-cluster-blowups-intra-cluster.pdf) | 107,037 | `9e4d9e27f874fbb493124296da5bf1f639b3753d676dd08a1f964c55464da99a` | [Zenodo](https://zenodo.org/records/25554684/files/Jung_2026_fractional-inhibition-cluster-blowups-intra-cluster.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25554684](https://doi.org/10.5281/zenodo.25554684) |
| 1.0.3 | 2026-12-22 | [10.5281/zenodo.25527381](https://doi.org/10.5281/zenodo.25527381) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25499535](https://doi.org/10.5281/zenodo.25499535) |
| 1.0.1 | 2026-12-19 | [10.5281/zenodo.25395457](https://doi.org/10.5281/zenodo.25395457) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25309393](https://doi.org/10.5281/zenodo.25309393) |

## Cite

```bibtex
@misc{jung25309392,
  author = {Jung, Henry Chan},
  title = {Fractional-inhibition cluster blowups, intra-cluster stability thresholds, and split-spectrum obstruction in competitive threshold-linear networks},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25554684}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
