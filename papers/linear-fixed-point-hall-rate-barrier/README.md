# Projective Collapse and Rate Bounds for Boolean Fixed-Point Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-30 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25788743](https://doi.org/10.5281/zenodo.25788743) · [All versions: 10.5281/zenodo.25301409](https://doi.org/10.5281/zenodo.25301409) · [Zenodo record](https://zenodo.org/records/25788743)

**Keywords:** oriented graphs, Boolean networks, binary linear codes, Hall matching, weight-enumerator bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an oriented graph A = (V, E) on n vertices with every vertex of out-degree exactly 2, the linear Boolean fixed-point set C = Fix (A) = ker_(𝔽₂)(H_(A)) ⊆ 𝔽₂^(n) is a binary linear code of dimension k = dim_(𝔽₂)(C) satisfying d_(min)(C) ≥ 3, 1 ∉ C, and Hall Dual Weight-3 Packing (ℒ₃: the bipartite incidence graph between V and the dual weight-3 triples 𝒯₃(C^(⟂)) admits a V-saturating matching). Preceding work introduced the local dual weight-3 packing levels ℒ₁, ℒ₂, motivating the four-level hierarchy ℒ₄ ⊊ ℒ₃ ⊊ ℒ₂ ⊊ ℒ₁ (whose final strict separation ℒ₄ ⊊ ℒ₃ is established here) and leaving open whether ℒ₃ already caps the asymptotic code rate below 1/2 (perhaps down to the Fano rate 3/7). We answer this question in the negative (the limsup equals exactly 1/2: every C ∈ ℒ₃ satisfies dim (C) ≤ ⌊n/2⌋), via a sharp projective dichotomy governed by d_(min)(C^(⟂)) ≥ 3 that separates automatic digon-freeness from forced-digon rate-1/2 constructions. First, we prove Projective Collapse: if C ∈ ℒ₃ is projective, then every V-saturating Hall matching v ↦ T_(v) is automatically digon-free, so C ⊆ Fix (A) for an oriented graph A with |N⁺(v)| = 2 for every v ∈ V; hence projective ℒ₃ obeys every rate upper bound valid for ℒ₄, in particular k_(max)^(lin)(n) ≤ ⌊n/2⌋. Second, without projectivity (d_(min)(C^(⟂)) = 2), ℒ₃ breaks cleanly past 3/7 all the way to asymptotic rate 1/2: for every odd m ≥ 5, our explicit strictly indecomposable doubling-core family D_(m) ([2m + 3, m, 4], 1 ∉ D_(m)) satisfies D_(m) ∈ ℒ₃ ℒ₄ with m forced digons and rate m/(2m + 3) → 1/2. Third, even when the codimension-c support rank bound k ≤ n − w_(max) + ⌊w_(max)/3⌋ is enforced simultaneously, D₁₁ (11/25 = 0.4400) and D₁₃ (13/29 ≈ 0.4483) surpass 3/7 with exact equality; gluing t copies of D₁₃ via (t − 1) bridge columns yields a strictly indecomposable family Γ_(t) ∈ ℒ₃ ℒ₄ ([30t − 1, 13t, 4], w_(max) = 24t, codimension-c slack t − 1) at asymptotic rate 13/30 > 3/7, replacing D₁₃ by D₁₅ for t ≥ 3 reaches the sharp uniform single-bridge ceiling 15/34 ≈ 0.4412, and mixed-block single-bridge D_(m)-chains raise the general single-bridge asymptotic rate under the codimension-c bound to its sharp asymptotic ceiling 4/9 ≈ 0.4444. At finite block count t under the single-bridge codimension-c condition M ≤ 16t − 3, the exact finite rate upper bound is (16t − 3)/(36t − 7) > 4/9 for odd t = 2a + 1 (attained tightly with zero slack by Γ̃_(a) = D₁₃ + (D₁₅, D₁₇)^(a), e.g. 45/101 at t = 3) and exactly 4/9 for even t = 2h (attained tightly with M = 16t − 4, w_(max) = 30t − 8, and zero slack by Γ̃_(h)^(even) = D₁₃ + D₁₅ + (D₁₅, D₁₇)^(h − 1), starting at [63, 28, 4] with w_(max) = 52), complemented by a rate-5/12 separation witness M₁₂ ∈ ℒ₃ ℒ₄ on 12 vertices. Finally, we prove the universal half-rate ceiling k ≤ ⌊n/2⌋ on ℒ₃, by peeling the Hall digraph and applying the directed Brooks theorem, and classify digon-cycles in any Hall matching: every digon-cycle of length L with 3 ∤ L forces x ≡ 0 (forbidden under full support), while L = 3q contributes at most 2 dimensions on 3q vertices.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| linear-fixed-point-hall-rate-barrier-reproduction-1.0.5.zip |  | `8a8de2aefb06dccd2f8895a90cca204369800bfbb2866bf4769810e4abb07f9e` | [Zenodo](https://zenodo.org/records/25788743/files/linear-fixed-point-hall-rate-barrier-reproduction-1.0.5.zip?download=1) |
| Jung_2026_linear-fixed-point-hall-rate-barrier.pdf |  | `4031dd5324a7fc1747d050995c1cc77f8145bdfb6af92ee6f68cc68883c27321` | [Zenodo](https://zenodo.org/records/25788743/files/Jung_2026_linear-fixed-point-hall-rate-barrier.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_hall_rate_barrier.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_hall_rate_barrier.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25788743](https://doi.org/10.5281/zenodo.25788743) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25771125](https://doi.org/10.5281/zenodo.25771125) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25760716](https://doi.org/10.5281/zenodo.25760716) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25648331](https://doi.org/10.5281/zenodo.25648331) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547844](https://doi.org/10.5281/zenodo.25547844) |

## Cite

```bibtex
@misc{jung25301409,
  author = {Jung, Henry Chan},
  title = {Projective Collapse and Rate Bounds for Boolean Fixed-Point Codes},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25788743}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
