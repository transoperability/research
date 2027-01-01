# Walks between complementary fair bisections of a necklace with k+1 cuts

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25775462](https://doi.org/10.5281/zenodo.25775462) · [All versions: 10.5281/zenodo.25547556](https://doi.org/10.5281/zenodo.25547556) · [Zenodo record](https://zenodo.org/records/25775462)

**Keywords:** fair necklace splitting, flip graph, Borsuk-Ulam theorem, envy-freeness up to one item, combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let N be a finite linearly ordered necklace whose beads are coloured with k ≥ 1 colours, each colour appearing an even number of times. For an integer r ≥ 0, let 𝒢_(r)(N) be the graph whose vertices are the fair bisections of N with at most r cuts, with two bisections adjacent whenever they differ in exactly two beads of the same colour. We give an independent topological proof of Conjecture 4.13 of Alon, Grabarz, Grytczuk, and Więcławska (arXiv:2612.09956v1), together with two companion discrete theorems. First, for every k ≥ 1 and every such necklace N, the graph 𝒢_(k + 1)(N) contains a connected component closed under exchanging the two sides, and hence contains a walk from some fair bisection to its complement. Our proof applies the Borsuk–Ulam theorem to an odd map S^(k + 1) → ℝ^(k) to obtain an antipodally symmetric connected component of the continuous zero set, removes any genericity assumption, bounds the cut count of every admissible rounding by k + 1, and uses local constancy of the rounding component to connect a bisection to its complement. Second, the bound k + 1 is sharp for every k ≥ 1: for N_(k)^(*) = a₁⁴a₂⁴⋯a_(k)⁴, the graph 𝒢_(k)(N_(k)^(*)) has exactly two vertices and no edge. Third, 𝒢₂(a^(2m)) is connected for every m ≥ 1, whereas for every k ≥ 2 an explicit necklace N_(k)^(iso) possesses a k-cut fair bisection that is isolated in 𝒢_(k + 1)(N_(k)^(iso)), so the walk cannot start from every fair bisection. Combined with Proposition 4.12 of Alon, Grabarz, Grytczuk, and Więcławska, the first result yields a single valuation-independent walk in 𝒢_(k + 1)(N) such that, for every non-negative additive bead valuation, some vertex of the walk (depending on the valuation) is an EF1 fair bisection. Exact integer and rational verifiers accompany the paper, checking 896 canonical necklaces in Python (k = 2 with n ≤ 12, k = 3, 4 with n = 8) and 2,796 (the k = 2 rows, n ≤ 14) in C. Conjecture 1.2 of the earlier paper remains open; on Question 4.11, see the public record cited in Section 1.

Open question. Conjecture 4.13 of [cited in the paper] holds for all k ≥ 1 and all finite open k-coloured necklaces with even colour multiplicities (Theorem (in the paper), an independent topological proof alongside the 8 December 2026 Lean 4 record [cited in the paper]), yielding a single valuation-independent walk in which every non-negative additive valuation finds an EF1 fair bisection (Corollary (in the paper)). The cut bound k + 1 is tight for every k ≥ 1 (Theorem (in the paper)), and 𝒢_(k + 1)(N) can …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| walks-between-complementary-fair-bisections-necklace-reproduction-1.0.2.zip |  | `a4a2e09c21582fc4575842ba3f51225f6c3337f3066de84648ac8c16eefa4f69` | [Zenodo](https://zenodo.org/records/25775462/files/walks-between-complementary-fair-bisections-necklace-reproduction-1.0.2.zip?download=1) |
| Jung_2026_walks-between-complementary-fair-bisections-necklace.pdf |  | `555838b3404e5aef72a058c26a767caa95f5dc9e232dcaf90307537d8a7047bb` | [Zenodo](https://zenodo.org/records/25775462/files/Jung_2026_walks-between-complementary-fair-bisections-necklace.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_necklace_walks.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `NecklaceWalksProof.lean`: `'NecklaceWalksProof.isolated_k3_certified' depends on axioms: [propext]`
- `verify_necklace_walks.c` (-O0, -O3): `ALL_PASS=1`
- `verify_necklace_walks.py` (-ISB, -ISBO): `ALL_PASS=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25775462](https://doi.org/10.5281/zenodo.25775462) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25617257](https://doi.org/10.5281/zenodo.25617257) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25547557](https://doi.org/10.5281/zenodo.25547557) |

## Cite

```bibtex
@misc{jung25547556,
  author = {Jung, Henry Chan},
  title = {Walks between complementary fair bisections of a necklace with k+1 cuts},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25775462}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
