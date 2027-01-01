# Value-Certified Bracketing for Bimodal Scalar Local Minimax Problems

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-27 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25673575](https://doi.org/10.5281/zenodo.25673575) · [All versions: 10.5281/zenodo.25289155](https://doi.org/10.5281/zenodo.25289155) · [Zenodo record](https://zenodo.org/records/25673575)

**Keywords:** local minimax, bimodal inner payoff, zero-order oracle, interval bisection, branch crossing, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The unimodal baseline solved the scalar local minimax bracketing problem of Chae, Kim, and Kim under a single-maximizer assumption, leaving multiple inner local maxima open. Here we relax the single-maximizer assumption to a bimodal inner payoff f(x, ⋅) with two separated inner local maxima b₁(x) ∈ J₁ and b₂(x) ∈ J₂ and upper envelope G(x) = max {G₁(x), G₂(x)}, where G_(r)(x) = f(x, b_(r)(x)). First, we prove an exact gradient-only impossibility result ((a)): adding a smooth local shift ϕ(y) constant on J₁ and J₂ leaves all partial derivatives (∂_(x)f, ∂_(y)f) identical on I × (J₁ ∪ J₂) while inverting the dominant branch and the sign of G^(′)(x). Second, pairing inner bisection on J₁, J₂ with zero-order value queries yields a joint branch-and-sign certificate |f(x, u₁) − f(x, u₂)| > L_(y)(ρ₁ + ρ₂) and |∂_(x)f(x, u_(r^(*)))| > L_(x)ρ_(r^(*)), augmented by a two-derivative equal-sign certificate |∂_(x)f(x, u_(r))| > L_(x)ρ_(r) for both r ∈ {1, 2} with equal signs ((b)). Under dyadic probing on power-of-two rounds with finite unknown stationary and branch-crossing set Z_(all) = Z₁ ∪ Z₂ ∪ {x: G₁(x) = G₂(x)} and opposite endpoint signs, every stage contracts the outer bracket to at most 3/4 of its length, and the brackets converge to a local minimizer of G (a local minimax point when one branch is active there; otherwise a branch crossing). Crucially, with the two-derivative certificate, only derivative separation |G_(r)^(′)(x)| ≥ c₁dist (x, Z_(all))^(p₁) is needed—no gap-separation lower bound on |G₁ − G₂| is required—to reach width ϵ in O(log²(1/ϵ)log log (1/ϵ)) combined value–gradient queries, with constants depending on z (exponentially via s₀ = 2^(m₀ − 1)) and the separation parameters (). Pure-rational dual-mode replay verifies 6 bimodal instances (5 with z = 1 over 96,600 scalar queries and 1 with z = 3 over 22,768 scalar queries; 119,368 total queries, 212 gap hits, 4 two-derivative hits, 36 outer stages per instance, ≤ 6 probes per stage) and 2 negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bimodal-minimax-bracketing-reproduction-1.0.6.zip |  | `da837e4c8c1719f5ceb0ddc19f4ea479a3cabe197b8c6717735d34a065c4c62d` | [Zenodo](https://zenodo.org/records/25673575/files/bimodal-minimax-bracketing-reproduction-1.0.6.zip?download=1) |
| Jung_2026_bimodal-minimax-bracketing.pdf |  | `0492052683d740a121d8132ae48adce474e7b84c74701da8ae24ead695d9acb4` | [Zenodo](https://zenodo.org/records/25673575/files/Jung_2026_bimodal-minimax-bracketing.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_bimodal_minimax.py` (-ISB, -ISBO): `BIMODAL_MINIMAX_PASS instances=6 stages=36 base5_queries=96600 z3_queries=22768 total_queries=119368 gap_hits=212 two_de`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25673575](https://doi.org/10.5281/zenodo.25673575) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25657181](https://doi.org/10.5281/zenodo.25657181) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25626210](https://doi.org/10.5281/zenodo.25626210) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615122](https://doi.org/10.5281/zenodo.25615122) |

## Cite

```bibtex
@misc{jung25289155,
  author = {Jung, Henry Chan},
  title = {Value-Certified Bracketing for Bimodal Scalar Local Minimax Problems},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25673575}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
