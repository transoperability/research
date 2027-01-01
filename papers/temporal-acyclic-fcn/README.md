# Temporal Spanning Trees and Exploration in Nearly Temporally Acyclic Graphs: FPT When a Feedback Connection Set Is Given, and Three Slices of the Exploration Question

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25619886](https://doi.org/10.5281/zenodo.25619886) · [All versions: 10.5281/zenodo.25619885](https://doi.org/10.5281/zenodo.25619885) · [Zenodo record](https://zenodo.org/records/25619886)

**Keywords:** temporal graphs, feedback connection number, temporal spanning tree, temporal exploration, fixed-parameter tractability, unicyclic graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Komusiewicz, Majumdar, Morawietz, and Sommer (arXiv:2612.39701v1, 2026) introduced the study of TEMPORAL SPANNING TREE (TST) and TEMPORAL EXPLORATION (TEXP) on nearly temporally acyclic graphs parameterized by the feedback connection number fcn, feedback vertex number fvn, and feedback edge number fen, leaving open two unnumbered questions in Section 6: whether TST admits an FPT-algorithm for fvn + fcn, and whether TEXP is polynomial-time solvable on always connected temporal graphs with fcn = 0. We give four results addressing these questions. First, when a strict feedback connection set F of size k is given as part of the input, strict TST is fixed-parameter tractable in fvn + k via a window-restricted version of the unique bi-path characterization (Lemmas 4.11–4.12 of) coupled with a colouring CSP on the remaining forest G[U]; because computing a minimum feedback connection set is W[1]-hard with respect to fvn + fcn (Haag et al.), we do not claim to compute F in FPT time. Second, on always connected temporal graphs with fcn_(strict) = 0 and a unicyclic footprint of cycle length k, we prove L ≤ 2 for k = 3 (exhaustive check of all non-constant triples), verify L ≤ k exhaustively for k ∈ {4, 5, 6}, and give a sharp even-cycle construction achieving L = k for every even k ≥ 4 (with odd-cycle linear schedules verified for k ∈ {5, 7, 9, 15}); the general upper bound L ≤ k for k ≥ 7 is left open. Third, on every always connected temporal graph with fcn_(strict) = 0 and lifetime L, every footprint edge appears in at least L − (n − 2) snapshots; this forces the footprint to be a static tree in two proved regimes: when every snapshot is a spanning tree and L ≥ n(n − 2) + 1, and when a single chord is added to a static tree and L ≥ 2n − 1. Whether L ≥ 2n − 1 forces acyclicity on arbitrary always connected fcn_(strict) = 0 graphs remains open; exhaustive search shows the largest lifetime with a non-tree footprint is exactly n for n = 4 and n = 5, which we state as a conjecture (L ≤ n). Fourth, using Lemma 3.3 of (locally non-repeating walks are simple paths), TEXP is polynomial-time solvable for L ≤ n when fcn_(strict) = 0 via dynamic programming. Together, these results yield a partial answer to the exploration question (covering L ≤ n, small unicyclic footprints k ≤ 6, and the two proved collapse regimes above); the general regime L ≥ n + 1 on arbitrary non-tree footprints remains open. All exhaustive solver checks for TST cover strict paths and |F| ≤ 2 at n = 4, 5; larger k and the non-strict case are hand proofs only.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_temporal-acyclic-fcn.pdf](Jung_2026_temporal-acyclic-fcn.pdf) | 117,913 | `2dc154062281e0cded2b7116f494d95bd5cb3f42a68c9fcda8498107367de6ba` | [Zenodo](https://zenodo.org/records/25619886/files/Jung_2026_temporal-acyclic-fcn.pdf?download=1) |
| temporal-acyclic-fcn-reproduction-1.0.0.zip | 164,744 | `d18ad7d674e7498f0016769d3847a501c6632c4ad848030d423b255a2c3b6c44` | [Zenodo](https://zenodo.org/records/25619886/files/temporal-acyclic-fcn-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TemporalAcyclicFcn.lean`: `'TemporalAcyclicFcs.thm4_one_bounce_deletion_vertex_count' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_temporal_acyclic.c` (-O0, -O3): `CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=2e126e028369edec`
- `check_independent_tst_texp.py` (-ISB, -ISBO): `RESULT A=PASS B=PASS C=PASS D=PASS`
- `check_parent_csp.py` (-ISB, -ISBO): `PARENT_CSP_PASS brute=0 dp_with_constraint=0 dp_without_constraint=1`
- `verify_temporal_acyclic.py` (-ISB, -ISBO): `CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=2e126e028369edec`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25619886](https://doi.org/10.5281/zenodo.25619886) |

## Cite

```bibtex
@misc{jung25619885,
  author = {Jung, Henry Chan},
  title = {Temporal Spanning Trees and Exploration in Nearly Temporally Acyclic Graphs: FPT When a Feedback Connection Set Is Given, and Three Slices of the Exploration Question},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25619886}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
