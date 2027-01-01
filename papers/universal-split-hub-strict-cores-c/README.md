# Universal Split-Hub Strict Cores and the C4-Petal Obstruction for Sparse-Hub Networks under Average Equal Treatment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25469051](https://doi.org/10.5281/zenodo.25469051) · [All versions: 10.5281/zenodo.25469050](https://doi.org/10.5281/zenodo.25469050) · [Zenodo record](https://zenodo.org/records/25469051)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, hedonic games, strict core, average equal treatment, sparse-hub networks, sun-rings

## Abstract

Prior strict-core constructions for Average Equal Treatment (avg-EQ) hedonic games established existence on isolated families—cycles C_(n) (n ≥ 11), edge-sharing cycle-books, and two-pole generalized theta graphs—leaving open whether a single local decomposition principle governs arbitrary multi-hub networks. We resolve this for all finite simple connected sparse-hub networks G = (V, E) whose hub set W = {w ∈ V: d_(G)(w) ≥ 3} ≠ ∅ satisfies dist_(G)(w, w^(′)) ≥ 3 for all distinct w, w^(′) ∈ W (so the closed hub neighborhoods H_(w) = N_(G)[w] are pairwise vertex-disjoint and G ⋃_(w ∈ W)H_(w) is a disjoint union of paths 𝒫_(rem)(G)). Defining the universal split-hub partition Π_(hub)^(split)(G) = {H_(w): w ∈ W} ∪ ⋃_(P ∈ 𝒫_(rem)(G))𝒫(P) via canonical path blocks of size at most 6, we prove an exact characterization: Π_(hub)^(split)(G) ∈ SC(G) holds universally across barbells, sun-rings, trees, lollipops, and flowers if and only if G contains no C₄-petal at a degree-3 hub. Whenever a degree-3 hub w lies on a 4-cycle C₄, that 4-cycle weakly blocks Π_(hub)^(split)(G) via an exact 2N − 1 tie on its two hub neighbors, and replacing H_(w) with the C₄-petal block repairs the partition into SC(G). Exact rational verification using pure integer and fractions.Fraction arithmetic (DIFF=0 across standard and optimized execution modes) confirms 17 exhaustive connected instances up to N = 16, 3 C₄-petal obstruction-and-repair cases, 2,690 algebraic inequalities, and 3/3 negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-split-hub-strict-cores-c-reproduction-1.0.0.zip | 96,138 | `418d4cb663dc8cd4a737234b0309d62b905966d6f6c28d848360eeb1b0ce16b3` | [Zenodo](https://zenodo.org/records/25469051/files/universal-split-hub-strict-cores-c-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_universal-split-hub-strict-cores-c.pdf](Jung_2026_universal-split-hub-strict-cores-c.pdf) | 91,022 | `f729fa045cbcac857dfccb83f144e80490522f8c6277783b3cb7950df0c5e0d0` | [Zenodo](https://zenodo.org/records/25469051/files/Jung_2026_universal-split-hub-strict-cores-c.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_sparse_hub_avg_eq.py` (-ISB, -ISBO): `VERIFIED_ALL: exhaustive=17, c4_repair_checks=3, alg_checks=2690, negative_controls=3/3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469051](https://doi.org/10.5281/zenodo.25469051) |

## Cite

```bibtex
@misc{jung25469050,
  author = {Jung, Henry Chan},
  title = {Universal Split-Hub Strict Cores and the C4-Petal Obstruction for Sparse-Hub Networks under Average Equal Treatment},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469051}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
