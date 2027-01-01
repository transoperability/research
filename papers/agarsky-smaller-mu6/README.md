# A Smaller Graph with μ = 6 on Agarsky's Core

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25733989](https://doi.org/10.5281/zenodo.25733989) · [All versions: 10.5281/zenodo.25617297](https://doi.org/10.5281/zenodo.25617297) · [Zenodo record](https://zenodo.org/records/25733989)

**Keywords:** longest paths, Gallai's question, empty intersection, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a connected graph G, let μ(G) denote the least number of longest paths in G whose vertex sets have empty common intersection (with μ(G) = ∞ if all longest paths share a vertex). Agarsky (arXiv:2612.39454v1, Theorem 1) constructed a connected graph G₁ on 342 vertices with exactly six longest paths of length L = 244 and μ(G₁) = 6, and asked in the concluding remarks for the smallest order of a graph with μ = 6. Keeping the exact 18-vertex, 26-edge core weights of Figure 1 of (with AJ = 16 and BK = 16) and shortening all three pendant arms uniformly by an integer k yields a smaller graph with μ = 6 than the 342-vertex graph G₁: at k = 20, the resulting graph G(20) has 282 vertices, exactly six longest paths of length L = 204, and μ = 6; at k = 21, the graph G(21) has 279 vertices, eight longest paths on seven distinct vertex sets of length L = 202, and μ = 6. Uniform shortening is the only way to shorten the arms while preserving the six-way tie on this fixed core. At k = 22 (|V| = 276, L = 201) two longest paths on one vertex set remain and μ = ∞, because a path ending inside a subdivided edge becomes strictly longer than all arm-to-arm paths; the same two paths are the unique longest vertex set for every 22 ≤ k ≤ 47 (the full range with nonnegative arm lengths), as verified by the enumeration in Section 3. Every graph G(k) reported here is verified over all simple paths, including paths that start or end inside subdivided edges, by core reduction (which also computes μ from the longest-path vertex sets) and by brute-force enumeration in C (which independently confirms |V|, |E|, L, the total simple-path count, and the longest-path count). In addition, subdividing only the three core edges EO, FJ, and GI once and taking arms (a_(K), a_(M), a_(R)) = (24, 46, 38) yields a bipartite μ = 6 graph on 279 vertices (287 edges, L = 202, 14 longest paths on 13 vertex sets, f = 1 on its twelve arm-to-arm longest sets), improving the bipartite upper bound from 692 (and the full-edge subdivision 572) to 279. All 29 one-step edge-length reductions and edge contractions of G(21) yield a 278-vertex graph with L = 202 and μ = ∞. The reductions, contractions, and subdivisions in Section 4 are checked by exact core reduction in the bundled verification script, and their total path counts are not independently confirmed by the C enumerator.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_agarsky-smaller-mu6.pdf |  | `5324a4ad5150e6532d7e4ae680a7a05a3386ac1fd573e577f5d70947dcc8db1d` | [Zenodo](https://zenodo.org/records/25733989/files/Jung_2026_agarsky-smaller-mu6.pdf?download=1) |
| agarsky-smaller-mu6-reproduction-1.0.6.zip |  | `503a9d46177c7318a826c77d87b1d97776ce55ea7417f2d42e9ad46414ffb4e5` | [Zenodo](https://zenodo.org/records/25733989/files/agarsky-smaller-mu6-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `brute_all_simple_paths.c`: `compiled, no output`
- `check_agarsky_arms.py` (-ISB, -ISBO): `RESULT OK fails=0`
- `gen_agarsky_graph.py` (-ISB, -ISBO): `DIGEST_ALL_48=7313a4a61cad5a63283043a2e918be5e2b777443d59ee1f042be7729f177e7db`
- `verify_agarsky_arms.py` (-ISB, -ISBO): `TOTAL_CHECKS=14 FAILS=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25733989](https://doi.org/10.5281/zenodo.25733989) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25725015](https://doi.org/10.5281/zenodo.25725015) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25718500](https://doi.org/10.5281/zenodo.25718500) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25671614](https://doi.org/10.5281/zenodo.25671614) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25628243](https://doi.org/10.5281/zenodo.25628243) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25617298](https://doi.org/10.5281/zenodo.25617298) |

## Cite

```bibtex
@misc{jung25617297,
  author = {Jung, Henry Chan},
  title = {A Smaller Graph with μ = 6 on Agarsky's Core},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25733989}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
