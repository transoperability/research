# Value-Certified Bracketing for Bimodal Scalar Local Minimax Problems

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25626210](https://doi.org/10.5281/zenodo.25626210) · [All versions: 10.5281/zenodo.25289155](https://doi.org/10.5281/zenodo.25289155) · [Zenodo record](https://zenodo.org/records/25626210)

**Keywords:** local minimax, bimodal inner payoff, zero-order oracle, interval bisection, branch crossing, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The unimodal baseline (doi:10.5281/zenodo.24979331) solved the scalar local minimax bracketing problem of Chae, Kim, and Kim under a single-maximizer assumption, leaving multiple inner local maxima open. Here we relax the single-crossing assumption to a bimodal inner payoff f(x, ⋅) with two separated inner local maxima b₁(x) ∈ J₁ and b₂(x) ∈ J₂ and upper envelope G(x) = max {G₁(x), G₂(x)}, where G_(r)(x) = f(x, b_(r)(x)). First, we prove an exact gradient-only impossibility result (): adding a smooth local shift ϕ(y) constant on J₁ and J₂ leaves all partial derivatives (∂_(x)f, ∂_(y)f) identical on I × (J₁ ∪ J₂) while inverting the dominant branch and the sign of G^(′)(x). Second, pairing inner bisection on J₁, J₂ with zero-order value queries yields a joint branch-and-sign certificate |f(x, u₁) − f(x, u₂)| > L_(y)(ρ₁ + ρ₂) and |∂_(x)f(x, u_(r^(*)))| > L_(x)ρ_(r^(*)). Under dyadic probing on power-of-two rounds with finite unknown stationary and branch-crossing set Z_(all) = Z₁ ∪ Z₂ ∪ {x: G₁(x) = G₂(x)}, every stage contracts the outer bracket to at most 3/4 of its length, and the brackets converge to a local minimizer of the envelope G (a local minimax point when one branch is active there; otherwise a branch crossing). If moreover |G₁ − G₂| ≥ c₀dist (x, Z_(all))^(p₀) and |G_(r)^(′)| ≥ c₁dist (x, Z_(all))^(p₁), width ϵ is reached in O(log²(1/ϵ)log log (1/ϵ)) combined value–gradient queries, with constants depending on z (exponentially via s₀ = 2^(m₀ − 1)) and the separation parameters (). Pure-rational dual-mode replay verifies 5 bimodal instances (4 nonsmooth branch crossings and 1 smooth dominant branch) over 36 outer stages (65,816 total queries, ≤ 6 probes per stage) and 2 negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_bimodal-minimax-bracketing.pdf](Jung_2026_bimodal-minimax-bracketing.pdf) | 128,197 | `3e24dd46c9bf1fd1fb487f9c89c198557337987ec78c4e5e15448454e15ee3ca` | [Zenodo](https://zenodo.org/records/25626210/files/Jung_2026_bimodal-minimax-bracketing.pdf?download=1) |
| bimodal-minimax-bracketing-reproduction-1.0.3.zip | 135,722 | `456cb3b1ff2c1060344f1db01eabd4a820a981520dc3437bbc1da0973cc7fe18` | [Zenodo](https://zenodo.org/records/25626210/files/bimodal-minimax-bracketing-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_bimodal_minimax.py` (-ISB, -ISBO): `BIMODAL_MINIMAX_PASS instances=5 stages=36 total_queries=65816 max_probes=6 neg_ctrl=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25626210](https://doi.org/10.5281/zenodo.25626210) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615122](https://doi.org/10.5281/zenodo.25615122) |
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25289156](https://doi.org/10.5281/zenodo.25289156) |

## Cite

```bibtex
@misc{jung25289155,
  author = {Jung, Henry Chan},
  title = {Value-Certified Bracketing for Bimodal Scalar Local Minimax Problems},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626210}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
