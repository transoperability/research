# Minimum Order and Median-Graph Spectrum of Coup-Unstable Networks 1 Introduction and summary of results

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25596598](https://doi.org/10.5281/zenodo.25596598) · [All versions: 10.5281/zenodo.25596597](https://doi.org/10.5281/zenodo.25596597) · [Zenodo record](https://zenodo.org/records/25596598)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, minimum order, median-graph spectrum, coup-unstable networks 1 introduction, coup-stability

## Abstract

In distance-based majority voting on a finite connected unweighted graph G, a vertex i is coup-stable (a discrete Condorcet winner) if no rival vertex j is strictly closer to more than half of all vertices. Jackson, Safi, and Sonin (arXiv:2612.10120v1, December 2026) constructed a 15-vertex graph and a 13-vertex median graph with no coup-stable node, without posing a minimum-order question. We determine the exact minimum orders in both classes. First, the minimum order of a connected unweighted graph with empty coup-stable set is n_(min) = 9: the 6-cycle with one pendant leaf at each of three alternating cycle vertices has no coup-stable node, whereas exhaustive labelled enumeration of all connected graphs on n ≤ 8 vertices (matching OEIS A001187 through 251,548,592 labelled connected graphs at n = 8) shows that every smaller connected graph has a coup-stable node. Second, among median graphs, coup-unstable instances exist if and only if n ∈ {13, 15} ∪ {n ≥ 17}. Using Mulder’s convex-expansion theorem from the 3-cube Q₃ with exact isomorphism reduction, we show that there are 0 coup-unstable median graphs for n ≤ 12, n = 14, and n = 16, exactly 2 at n = 13 (Jackson, Safi, and Sonin’s Q₃-plus-leaves example and one variant with a 2-path at the heavy corner), and 32 at n = 15; two explicit infinite families of Q₃-plus-pendant median graphs realize every odd n ≥ 13 and every even n ≥ 18. All enumerations and algebraic identities are backed by reproducible exact-integer Python and C99 scripts.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_minimum-order-median-graph-spectrum-coup.pdf](Jung_2026_minimum-order-median-graph-spectrum-coup.pdf) | 101,452 | `a647d6a6bce666466cf5f54977e4f72a4a67f0b7cfe32e641d89c57a4be9b8fc` | [Zenodo](https://zenodo.org/records/25596598/files/Jung_2026_minimum-order-median-graph-spectrum-coup.pdf?download=1) |
| minimum-order-median-graph-spectrum-coup-reproduction-1.0.0.zip | 135,980 | `d66a010cbe94a78b433fd43e12904b78ef5e64717f73b502548c3d5f2fd93f58` | [Zenodo](https://zenodo.org/records/25596598/files/minimum-order-median-graph-spectrum-coup-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `JacksonPoliticalNetworksMedianCoup.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_coup.py`, `exhaustive_all_labelled_c99.c`, `main.tex`, `median_spectrum_from_q3.py`, `verify_jackson_median_coup.py`, `verify_jackson_median_coup_c99.c`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `JacksonPoliticalNetworksMedianCoup.lean`: `'JacksonPoliticalNetworksMedianCoup.thm16_Q5_tightness_witness' does not depend on any axioms`
- `exhaustive_all_labelled_c99.c`: `compiled, no output`
- `verify_jackson_median_coup_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_coup.py` (-ISB, -ISBO): `STATUS=PASS_ALL`
- `median_spectrum_from_q3.py` (-ISB, -ISBO): `n=12 median_graphs=89 trees=0 CS_empty=0 []`
- `verify_jackson_median_coup.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25596598](https://doi.org/10.5281/zenodo.25596598) |

## Cite

```bibtex
@misc{jung25596597,
  author = {Jung, Henry Chan},
  title = {Minimum Order and Median-Graph Spectrum of Coup-Unstable Networks 1 Introduction and summary of results},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25596598}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
