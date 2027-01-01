# Minimum Order and Median-Graph Spectrum of Coup-Unstable Networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25741276](https://doi.org/10.5281/zenodo.25741276) · [All versions: 10.5281/zenodo.25596597](https://doi.org/10.5281/zenodo.25596597) · [Zenodo record](https://zenodo.org/records/25741276)

**Keywords:** coup-stability, Condorcet winner, median graphs, political networks, convex expansion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In distance-based majority voting on a finite connected unweighted graph G, a vertex i is coup-stable (a discrete Condorcet winner) if no rival vertex j is strictly closer to more than half of all vertices. Jackson, Safi, and Sonin (arXiv:2612.10120v1, December 2026) constructed a 15-vertex graph and a 13-vertex median graph with no coup-stable node, without posing a minimum-order question. We determine the exact minimum orders in both classes. First, the minimum order of a connected unweighted graph with empty coup-stable set is n_(min) = 9: the 6-cycle with one pendant leaf at each of three alternating cycle vertices has no coup-stable node, whereas exhaustive labelled enumeration of all connected graphs on n ≤ 8 vertices (matching OEIS A001187 through 251,548,592 labelled connected graphs at n = 8) shows that every smaller connected graph has a coup-stable node. Second, among median graphs, coup-unstable instances exist if and only if n ∈ {13, 15} ∪ {n ≥ 17}. Using Mulder’s convex-expansion theorem from the 3-cube Q₃ with exact isomorphism reduction, we show that there are 0 coup-unstable median graphs for n ≤ 12, n = 14, and n = 16, exactly 2 at n = 13 (Jackson, Safi, and Sonin’s Q₃-plus-leaves example and one variant with a 2-path at the heavy corner), and 32 at n = 15; two explicit infinite families of Q₃-plus-pendant median graphs realize every odd n ≥ 13 and every even n ≥ 18. All enumerations and algebraic identities are backed by reproducible exact-integer Python and C99 scripts and archived enumeration logs. Keywords: coup-stability, Condorcet winner, median graphs, political networks, convex expansion, B2AGI, Transoperability, Theory of Transoperability, ToT.

Open question. Higher-order census beyond n = 9. Exhaustive isomorph-free generation (max degree ≤ 4, forced by Proposition 1 of [cited in the paper]; 1,929 connected 8-vertex graphs matching OEIS A112410 and 116,407 extensions verified by check_order9_and_weighted_min.py) gives exactly three connected graphs of order 9 with CS (G) = ∅, having 9, 10, and 11 edges; H₉ is the unique one with 9 edges. For every n = 9 and n ≥ 11, take C₆ and attach a_(h) − 1 pendant leaves to each of three alternating vertices h, …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_minimum-order-median-graph-spectrum-coup.pdf |  | `f5f59a7d6bb1173f4a96bb4a174f999030405cf89699d179151a2f7556c2e525` | [Zenodo](https://zenodo.org/records/25741276/files/Jung_2026_minimum-order-median-graph-spectrum-coup.pdf?download=1) |
| minimum-order-median-graph-spectrum-coup-reproduction-1.0.4.zip |  | `11cf60781b5eb256d3ad3a933d281117502750cfe29698c1770f617c67f850d6` | [Zenodo](https://zenodo.org/records/25741276/files/minimum-order-median-graph-spectrum-coup-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `JacksonPoliticalNetworksMedianCoup.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_coup.py`, `exhaustive_all_labelled_c99.c`, `main.tex`, `median_spectrum_from_q3.py`, `verify_jackson_median_coup.py`, `verify_jackson_median_coup_c99.c`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `JacksonPoliticalNetworksMedianCoup.lean`: `'JacksonPoliticalNetworksMedianCoup.thm16_Q5_tightness_witness' does not depend on any axioms`
- `exhaustive_all_labelled_c99.c` (-O0, -O3): `n=5 labelled_connected=728 prop1_skipped=0 CS_empty=0`
- `verify_jackson_median_coup_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_coup.py` (-ISB, -ISBO): `STATUS=PASS_ALL`
- `check_n15_invariants.py` (-ISB, -ISBO): `STATUS=PASS_ALL`
- `check_order9_and_weighted_min.py` (-ISB, -ISBO): `STATUS=PASS_ALL`
- `median_spectrum_from_q3.py` (-ISB, -ISBO): `STATUS=PASS_ALL`
- `verify_jackson_median_coup.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25741276](https://doi.org/10.5281/zenodo.25741276) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25736793](https://doi.org/10.5281/zenodo.25736793) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25734041](https://doi.org/10.5281/zenodo.25734041) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25729432](https://doi.org/10.5281/zenodo.25729432) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25596598](https://doi.org/10.5281/zenodo.25596598) |

## Cite

```bibtex
@misc{jung25596597,
  author = {Jung, Henry Chan},
  title = {Minimum Order and Median-Graph Spectrum of Coup-Unstable Networks},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25741276}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
