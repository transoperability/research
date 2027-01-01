# Temporal Spanning Trees and Exploration in Nearly Acyclic Temporal Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-28 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25708276](https://doi.org/10.5281/zenodo.25708276) · [All versions: 10.5281/zenodo.25619885](https://doi.org/10.5281/zenodo.25619885) · [Zenodo record](https://zenodo.org/records/25708276)

**Keywords:** temporal graphs, feedback connection number, temporal spanning tree, temporal exploration, fixed-parameter tractability, unicyclic graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Komusiewicz, Majumdar, Morawietz, and Sommer (arXiv:2612.39701v1, 2026) introduced the study of TEMPORAL SPANNING TREE (TST) and TEMPORAL EXPLORATION (TEXP) on nearly temporally acyclic graphs parameterized by the feedback connection number fcn, feedback vertex number fvn, and feedback edge number fen, leaving open three unnumbered questions in Section 6; we address two of them: whether TST admits an FPT-algorithm for fvn + fcn, and whether TEXP is polynomial-time solvable on always connected temporal graphs with fcn = 0. We give four results addressing these questions. First, when a strict feedback connection set F of size k is given as part of the input, strict TST is fixed-parameter tractable in fvn + k via a window-restricted version of the unique bi-path characterization (Lemmas 4.11 and 4.12 of, generalized to windows) coupled with a colouring CSP on the remaining forest G[U]; because computing a minimum feedback connection set is W[1]-hard with respect to fvn + fcn (Haag et al.), we do not claim to compute F in FPT time. Second, on always connected temporal graphs with fcn_(strict) = 0 and a unicyclic footprint of cycle length k ≥ 3, we prove the general upper bound L ≤ k for every k ≥ 3 (with L ≤ 2 for k = 3) and give explicit constructions achieving the exact maximum L = k for every k ≥ 4 (even and odd); consequently, strict TEXP is polynomial-time solvable on all always connected unicyclic graphs with fcn_(strict) = 0. Third, on every always connected temporal graph with fcn_(strict) = 0 and lifetime L, every footprint edge appears in at least L − (n − 2) snapshots; this forces the footprint to be a static tree in two proved regimes: when every snapshot is a spanning tree and L ≥ n(n − 2) + 1, and when a single chord creating a cycle of length k is added to a static tree and L ≥ k (sharp, and a corollary of(b)). Whether L ≥ 2n − 1 forces acyclicity on arbitrary always connected fcn_(strict) = 0 graphs remains open; exhaustive search shows the largest lifetime with a non-tree footprint is exactly n for n = 4 and n = 5, which we state as a conjecture (L ≤ n). Fourth, using Lemma 3.3 of (locally non-repeating walks are simple paths), TEXP is polynomial-time solvable for L ≤ n when fcn_(strict) = 0 via dynamic programming. Together, these results yield a partial answer to the exploration question (covering L ≤ n, all unicyclic footprints k ≥ 3, and the two proved collapse regimes above); the general regime L ≥ n + 1 on arbitrary non-tree footprints remains open. All exhaustive solver checks for TEMPORAL SPANNING TREE cover strict paths and |F| ≤ 2 at n = 4, 5; larger k is a hand proof only, and the non-strict case is not treated here.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_temporal-acyclic-fcn.pdf |  | `4353b4dce26f8ad5e3eb60c79222ef14fb7078a4ee6c544b7b2ff252655170f3` | [Zenodo](https://zenodo.org/records/25708276/files/Jung_2026_temporal-acyclic-fcn.pdf?download=1) |
| temporal-acyclic-fcn-reproduction-1.0.7.zip |  | `99bf64c924dcdac776f1d9505785fed46989491643924fcf2f932cb58e04e3b7` | [Zenodo](https://zenodo.org/records/25708276/files/temporal-acyclic-fcn-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TemporalAcyclicFcn.lean`: `'TemporalAcyclicFcs.thm4_one_bounce_deletion_vertex_count' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_temporal_acyclic.c` (-O0, -O3): `CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=2e126e028369edec`
- `check_independent_tst_texp.py` (-ISB, -ISBO): `RESULT A=PASS B=PASS C=PASS D=PASS`
- `check_parent_csp.py` (-ISB, -ISBO): `PARENT_CSP_PASS brute=0 dp_with_constraint=0 dp_without_constraint=1`
- `verify_temporal_acyclic.py` (-ISB, -ISBO): `CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=2e126e028369edec`
- `verify_v107_gifts.py` (-ISB, -ISBO): `V107_GIFTS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25708276](https://doi.org/10.5281/zenodo.25708276) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25697499](https://doi.org/10.5281/zenodo.25697499) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25695697](https://doi.org/10.5281/zenodo.25695697) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25690361](https://doi.org/10.5281/zenodo.25690361) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25687033](https://doi.org/10.5281/zenodo.25687033) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25675978](https://doi.org/10.5281/zenodo.25675978) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25619886](https://doi.org/10.5281/zenodo.25619886) |

## Cite

```bibtex
@misc{jung25619885,
  author = {Jung, Henry Chan},
  title = {Temporal Spanning Trees and Exploration in Nearly Acyclic Temporal Graphs},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25708276}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
