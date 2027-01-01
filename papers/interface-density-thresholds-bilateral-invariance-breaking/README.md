# Interface-Density Thresholds for Local-Star Collapse in Biregular Clusters under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-29 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25724468](https://doi.org/10.5281/zenodo.25724468) · [All versions: 10.5281/zenodo.25466152](https://doi.org/10.5281/zenodo.25466152) · [Zenodo record](https://zenodo.org/records/25724468)

**Keywords:** avg-EQ, biregular bipartite interface, invariance breaking, local-star collapse, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

Two 35-vertex heavy-rim biregular clusters at k = 4, r = 4, B_(r) = C₄, d₁ = d₂ = 1, and p_(v) = 20 pendant leaves share identical rim and interface degrees yet behave oppositely under the average-based equal-treatment (avg-EQ) altruistic hedonic game of Kerkmann et al. (with blocking coalitions restricted to be connected): (4K₁, C₄; I(1, 1)) has slope σ_(rim) = −4 and scaled payoff gap −12 < 0, so the local star H_(v₀) strictly blocks the grand coalition V in SC(G), whereas (C₄, C₄; I(1, 1)) has slope σ_(rim) = −2 and gap +60 > 0 at p_(v) = 20 (remaining a non-blocker through p_(v) = 49, a weak blocker at p_(v) = 50, and a strict blocker at p_(v) = 51), while raising interface density to d₁ = d₂ = 3 restores σ_(rim) = +4 > 0 and immunity for all p_(v) ≥ 1. Theorem 1 establishes the exact naked-core apex and rim payoff-gap identities for any biregular interface G(H_(k), B_(r); d₁, d₂) (k ≥ 3, r ≥ 4) and proves that, for fixed r and density c = d₁/r = d₂/k, at order N = 2m with a d_(B)-regular rim, the hub-veto threshold scales linearly with c as δ_min = √(2 d_1 d_2) + O(1) = c√(2rk) + O(1) (refined to real root δ^* = √(2 d_1 d_2) + (1)/(2) + o(1)). Theorem 2 derives exact heavy-rim and heavy-apex local-star identities in terms of the graph cut ∂_(H_(k))(N_(I)(v₀)) and local interface overlap E_(I)(v₀), proving that universal H_(k)-invariance holds iff d₂ = k, universal B_(r)-invariance holds iff d₁ = r, and local-star immunity collapses into strict connected-coalition SC(G) blocking for all sufficiently large p_(v) whenever σ_(rim) < 0 (for H_(k) = kK₁, B_(r) = C_(r), k = r, and minimal overlap E_(I)(v₀) = 0, this gives an O(√(k)) degree threshold d ≈ 2√(k), i.e., O(1/√(k)) density d/k). All 2,949 checks (1,039 independent Theorem 1 identity/graph checks, 1,641 algebraic-rearrangement grid checks, and 269 Theorem 2, all-member contrast, k = r = 100 step-3 circulant, and exhaustive SC(G) checks) pass in exact rational arithmetic.

Open question. Replace the (d₁, d₂)-biregular interface with an irregular bipartite interface having heterogeneous degree sequence {d_(I)(a)} or asymmetric leaf attachments on N_(I)(v₀): how does interface degree variance shift the √(2 d_1 d_2) hub threshold (and its +1/2 constant) and the local-star collapse boundary?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| interface-density-thresholds-bilateral-invariance-breaking-reproduction-1.0.2.zip |  | `ee17e6e7d0cf3c8256923e03687cf9747b35b3f978520461ef66a8ea25501428` | [Zenodo](https://zenodo.org/records/25724468/files/interface-density-thresholds-bilateral-invariance-breaking-reproduction-1.0.2.zip?download=1) |
| Jung_2026_interface-density-thresholds-bilateral-invariance-breaking.pdf |  | `de6f28c2485b8197fc8361bd1e75cd3b22feec01d659b52663d1e79224d5b86a` | [Zenodo](https://zenodo.org/records/25724468/files/Jung_2026_interface-density-thresholds-bilateral-invariance-breaking.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_biregular_avg_eq.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_biregular_avg_eq.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25724468](https://doi.org/10.5281/zenodo.25724468) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25507066](https://doi.org/10.5281/zenodo.25507066) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466153](https://doi.org/10.5281/zenodo.25466153) |

## Cite

```bibtex
@misc{jung25466152,
  author = {Jung, Henry Chan},
  title = {Interface-Density Thresholds for Local-Star Collapse in Biregular Clusters under avg-EQ},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25724468}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
