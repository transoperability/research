# A Smaller Graph with μ = 6 on Agarsky's Core

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25628243](https://doi.org/10.5281/zenodo.25628243) · [All versions: 10.5281/zenodo.25617297](https://doi.org/10.5281/zenodo.25617297) · [Zenodo record](https://zenodo.org/records/25628243)

**Keywords:** longest paths, Gallai's question, empty intersection, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a connected graph G, let μ(G) denote the least number of longest paths in G whose vertex sets have empty common intersection (with μ(G) = ∞ if all longest paths share a vertex). Agarsky (arXiv:2612.39454v1, Theorem 1) constructed a connected graph G₁ on 342 vertices with exactly six longest paths of length L = 244 and μ(G₁) = 6, and asked in the concluding remarks for the smallest order of a graph with μ = 6. We observe as a corollary of Agarsky’s construction that keeping the exact 18-vertex, 26-edge core weights of Figure 1 of (with AJ = 16 and BK = 16) and shortening all three pendant arms uniformly by an integer k yields a smaller graph with μ = 6 than the 342-vertex graph G₁: at k = 20, the resulting graph G(20) has 282 vertices, exactly six longest paths of length L = 204, μ = 6, and minimum distance sum 1; at k = 21, the graph G(21) has 279 vertices, eight longest paths on seven distinct vertex sets of length L = 202, and μ = 6. Uniform shortening is the only way to shorten the arms while preserving the six-way tie on this fixed core. At k = 22 (|V| = 276, L = 201) two longest paths on one vertex set remain and μ = ∞, because a path ending inside a subdivided edge becomes strictly longer than all arm-to-arm paths; the same two paths are the unique longest vertex set for every 22 ≤ k ≤ 47 (the full range with nonnegative arm lengths), as verified by the enumeration in Section 3. Every graph reported here is verified over all simple paths, including paths that start or end inside subdivided edges, by core reduction (which also computes μ from the longest-path vertex sets) and by brute-force enumeration in C (which independently confirms |V|, |E|, L, the total simple-path count, and the longest-path count).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_agarsky-smaller-mu6.pdf](Jung_2026_agarsky-smaller-mu6.pdf) | 74,502 | `fb6af9b31d4ce86a4fb7da18c61edc79c8ca38ca6f9957911de05ee7e37ff0e9` | [Zenodo](https://zenodo.org/records/25628243/files/Jung_2026_agarsky-smaller-mu6.pdf?download=1) |
| agarsky-smaller-mu6-reproduction-1.0.1.zip | 92,085 | `74e349877d869b30f09a6f5f880d26151c572c1d226058c7c984c525a5acd803` | [Zenodo](https://zenodo.org/records/25628243/files/agarsky-smaller-mu6-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `brute_all_simple_paths.c`: `compiled, no output`
- `check_agarsky_arms.py` (-ISB, -ISBO): `RESULT OK fails=0`
- `gen_agarsky_graph.py` (-ISB, -ISBO): `340 341`
- `verify_agarsky_arms.py` (-ISB, -ISBO): `TOTAL_CHECKS=11 FAILS=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25628243](https://doi.org/10.5281/zenodo.25628243) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25617298](https://doi.org/10.5281/zenodo.25617298) |

## Cite

```bibtex
@misc{jung25617297,
  author = {Jung, Henry Chan},
  title = {A Smaller Graph with μ = 6 on Agarsky's Core},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25628243}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
