# The Exact 8t/5 Pentagon Threshold and Universal Odd-Cycle Hierarchy for Crossing Cuts Under Tree Packing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25722615](https://doi.org/10.5281/zenodo.25722615) · [All versions: 10.5281/zenodo.25642217](https://doi.org/10.5281/zenodo.25642217) · [Zenodo record](https://zenodo.org/records/25722615)

**Keywords:** graph theory, tree packing, crossing cuts, odd girth, Walecki construction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a multigraph G = (V, E) with t ≥ 1 edge-disjoint spanning trees and a fixed root r₀ ∈ V, cuts S ⊂ V {r₀} of size at most 3t/2 form a bipartite crossing graph 𝒳(G), forbidding all odd cycles (a direct consequence of below, since every odd cycle has maximum cut strictly above 3t/2). Above 3t/2, a direct tree-packing bound forces max_(i)|δ_(G)(S_(i))| ≥ ⌈(2k − 1)t/k⌉ on any clique K_(k) (k ≥ 2), giving ⌈5t/3⌉ for triangles (K₃). Shifting from cliques to odd cycles C_(2r + 1) (r ≥ 1), we prove that any 2r + 1 shores forming a C_(2r + 1) in 𝒳(G) satisfy ∑_i=1^2r+1 |δ_G(S_i)| ≥ (3r+2)t and max_(i)|δ_(G)(S_(i))| ≥ ⌈(3r + 2)t/(2r + 1)⌉, with equality in the sum bound exactly when every tree achieves |I_(j)| = r with remaining cuts 2 and no edge outside the t trees crosses any S_(i). For pentagons (r = 2, C₅), we prove that ⌈8t/5⌉ is exact for every t ≥ 1 by lifting a six-vertex five-cycle template along t edge-disjoint Hamiltonian paths of K_(2t + 1) (Walecki) to a simple graph on 6(2t + 1) vertices. Because ⌈8t/5⌉ < ⌈5t/3⌉ for t ∈ {5, 8, 10, 11} and all t ≥ 13, these constructions exhibit triangle-free, non-bipartite crossing graphs containing an induced C₅. We also note that a star template settles C_(2r + 1) exactness for all r ≥ 2 and t ∈ {1, 2}, and that the single-tree argument generalizes to max_(i)|δ_(G)(S_(i))| ≥ (2 − 1/χ_(f)(H))t for any crossing graph H. Full-graph pure-integer verification confirms all identities, star-template lifts, negative controls, and exact cut maxima for 1 ≤ t ≤ 20 (516 aggregate checks, 0 failures).

Open question. Open: (1) For r ≥ 3 (C₇ and higher odd cycles) and t ≥ 3, is ⌈(3r + 2)t/(2r + 1)⌉ exact on simple graphs, and does there exist a finite template attaining the sum-bound equality condition (|I_(j)| = r, remaining cuts equal to 2, and no outside edge crossing any S_(i))? For t ∈ {1, 2} the bound is exact for every r ≥ 2: take a root with 2r + 1 leaves, the 2r + 1 adjacent leaf pairs as shores (an induced C_(2r + 1)), and t copies of the root–leaf star as the spanning trees, lifted to a simple …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-8t-5-pentagon-threshold-universal-reproduction-1.0.2.zip |  | `c92ce0b4bf2d2417fddef123e563e20575865a0a69fdced016e6427c9c4640fe` | [Zenodo](https://zenodo.org/records/25722615/files/exact-8t-5-pentagon-threshold-universal-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-8t-5-pentagon-threshold-universal.pdf |  | `20a965a175bef55467cf99625bc2081bc55e4c097208a51beb06c01277962b31` | [Zenodo](https://zenodo.org/records/25722615/files/Jung_2026_exact-8t-5-pentagon-threshold-universal.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `PENTAGON_THRESHOLD_PASS checks=516 fails=0 lifted_t_max=20 sep_cases=12 star_cases=8 neg_ctrl=3 full_graph=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25722615](https://doi.org/10.5281/zenodo.25722615) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25668995](https://doi.org/10.5281/zenodo.25668995) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25642218](https://doi.org/10.5281/zenodo.25642218) |

## Cite

```bibtex
@misc{jung25642217,
  author = {Jung, Henry Chan},
  title = {The Exact 8t/5 Pentagon Threshold and Universal Odd-Cycle Hierarchy for Crossing Cuts Under Tree Packing},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25722615}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
