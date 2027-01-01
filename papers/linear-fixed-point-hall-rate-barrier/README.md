# Projective Collapse, Asymptotic Rate-1/2 Barriers in Hall Dual Weight-3 Packing, and Digon-Cycle Obstructions for Linear Boolean Fixed-Point Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25648331](https://doi.org/10.5281/zenodo.25648331) · [All versions: 10.5281/zenodo.25301409](https://doi.org/10.5281/zenodo.25301409) · [Zenodo record](https://zenodo.org/records/25648331)

**Keywords:** oriented graphs, Boolean networks, binary linear codes, Hall matching, weight-enumerator bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an oriented graph A = (V, E) on n vertices with every vertex of out-degree exactly 2, the linear Boolean fixed-point set C = Fix (A) = ker_(𝔽₂)(H_(A)) ⊆ 𝔽₂^(n) is a binary linear code of dimension k = dim_(𝔽₂)(C) satisfying d_(min)(C) ≥ 3, 1 ∉ C, and Hall Dual Weight-3 Packing (ℒ₃: the bipartite incidence graph between V and the dual weight-3 triples 𝒯₃(C^(⟂)) admits a V-saturating matching). Preceding work established the strict four-level local obstruction hierarchy ℒ₄ ⊊ ℒ₃ ⊊ ℒ₂ ⊊ ℒ₁ and left open whether ℒ₃ already caps the asymptotic code rate below 1/2 (perhaps down to the Fano rate 3/7). We answer this question in the negative (the limsup reaches at least 1/2; the exact limit in [1/2, 2/3] remains open), via a sharp projective dichotomy governed by d_(min)(C^(⟂)) ≥ 3 that separates automatic digon-freeness from forced-digon rate-1/2 constructions. First, we prove Projective Collapse: if C ∈ ℒ₃ is projective, then every V-saturating Hall matching v ↦ T_(v) is automatically digon-free, so C ⊆ Fix (A) for an oriented graph A with |N⁺(v)| = 2 for every v ∈ V; hence projective ℒ₃ obeys every rate upper bound valid for ℒ₄, in particular k_(max)^(lin)(n) ≤ ⌊n/2⌋. Second, without projectivity (d_(min)(C^(⟂)) = 2), ℒ₃ breaks cleanly past 3/7 all the way to asymptotic rate 1/2: for every odd m ≥ 5, our explicit strictly indecomposable doubling-core family D_(m) ([2m + 3, m, 4], 1 ∉ D_(m)) satisfies D_(m) ∈ ℒ₃ ℒ₄ with m forced digons and rate m/(2m + 3) → 1/2. Third, even when the codimension-c support rank bound k ≤ n − w_(max) + ⌊w_(max)/3⌋ is enforced simultaneously, D₁₁ (11/25 = 0.4400) and D₁₃ (13/29 ≈ 0.4483) surpass 3/7 with exact equality; gluing t copies of D₁₃ via (t − 1) bridge columns yields a strictly indecomposable family Γ_(t) ∈ ℒ₃ ℒ₄ ([30t − 1, 13t, 4], w_(max) = 24t, codimension-c slack t − 1) at asymptotic rate 13/30 > 3/7, complemented by a rate-5/12 separation witness M₁₂ ∈ ℒ₃ ℒ₄ on 12 vertices. Finally, we prove a universal support-rank ceiling k ≤ ⌊2n/3⌋ on ℒ₃ and classify digon-cycles in any Hall matching: every digon-cycle of length L with 3 ∤ L forces x ≡ 0 (forbidden under full support), while L = 3q contributes at most 2 dimensions on 3q vertices.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| linear-fixed-point-hall-rate-barrier-reproduction-1.0.2.zip | 161,197 | `be66ed2eddb69fab50ff2c6af7fdab041d145a110689c6115798715365ad4457` | [Zenodo](https://zenodo.org/records/25648331/files/linear-fixed-point-hall-rate-barrier-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_linear-fixed-point-hall-rate-barrier.pdf](Jung_2026_linear-fixed-point-hall-rate-barrier.pdf) | 140,260 | `b7a70093f4f52bf39d346bb36e4fdbff2c0dd36b10b4cd0bf9ebaa39d5586383` | [Zenodo](https://zenodo.org/records/25648331/files/Jung_2026_linear-fixed-point-hall-rate-barrier.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_hall_rate_barrier.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hall_rate_barrier.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25648331](https://doi.org/10.5281/zenodo.25648331) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547844](https://doi.org/10.5281/zenodo.25547844) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25301410](https://doi.org/10.5281/zenodo.25301410) |

## Cite

```bibtex
@misc{jung25301409,
  author = {Jung, Henry Chan},
  title = {Projective Collapse, Asymptotic Rate-1/2 Barriers in Hall Dual Weight-3 Packing, and Digon-Cycle Obstructions for Linear Boolean Fixed-Point Codes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648331}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
