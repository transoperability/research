# Exact Bounded-Cell Discrepancy and Sharper Crossing-Discrepancy Bounds for Planar Line Arrangements

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25607536](https://doi.org/10.5281/zenodo.25607536) · [All versions: 10.5281/zenodo.25551321](https://doi.org/10.5281/zenodo.25551321) · [Zenodo record](https://zenodo.org/records/25607536)

**Keywords:** line arrangements, bounded cells, discrepancy, Euler formula, discrete geometry, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Motivated by a question of Volkmar Welker, Imre Bárány (arXiv:2609.23203v1, 2026) bounded the minimum bounded-cell discrepancy disc_(BC)(n) and crossing discrepancy disc_(X)(n) over planar arrangements of n ≥ 3 distinct lines that are neither all parallel nor all concurrent, proving max (1, (n − 14)/3) ≤ disc_(BC)(n) ≤ 2(n − 2) and max (1, (n − 14)/6) ≤ disc_(X)(n) ≤ n − 2, and closing with the remark: “quite possibly, disc_(BC)(n) = 2(n − 2).” We confirm this remark completely: disc_(BC)(n) = 2(n − 2) for every n ≥ 3, with equality if and only if the arrangement consists of n − 1 parallel lines and one transversal. The proof uses only Euler’s formula via two exact identities on the cone and strip skeletons, avoiding the Crossing Lemma. For crossing discrepancy, we construct an explicit two-pencil family giving disc_(X)(n) ≤ ⌊(2n + 1)/3⌋ < n − 2 for all n ≥ 8 (with small witnesses giving disc_(X)(n) < n − 2 for all n ≥ 5) and asymptotic ratio disc_(X)/|X| → 1/3, below Valtr’s 1/2. Finally, replacing the Crossing Lemma by Euler’s bound yields first disc_(X)(n) ≥ max (1, ⌈(n − 6)/4⌉) and then, via an augmented cone skeleton and slope exclusion, the sharper bound disc_(X)(n) ≥ ⌈(n − 2)/2⌉ for all n ≥ 3, determining disc_(X)(5) = 2 exactly. Consequently 1/2 ≤ liminf_(n → ∞)disc_(X)(n)/n ≤ limsup_(n → ∞)disc_(X)(n)/n ≤ 2/3; existence of the limit and whether inf disc_(X)(ℒ)/|X(ℒ)| > 0 remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_barany-bounded-cell-discrepancy.pdf |  | `cc51b28a27d94570ddc39b1affd2ce4458b0a7f8968b9190bdede6e91e689351` | [Zenodo](https://zenodo.org/records/25607536/files/Jung_2026_barany-bounded-cell-discrepancy.pdf?download=1) |
| barany-bounded-cell-discrepancy-reproduction-1.0.1.zip |  | `f41060e432f2c49a9a2a58122be1a16d0e3d4a65c2744f14d9a9aab6c1a5a91f` | [Zenodo](https://zenodo.org/records/25607536/files/barany-bounded-cell-discrepancy-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Barany2609DiscrepancyExact.lean`: `'Barany2609DiscrepancyExact.thm3_k1_eq_1_s_ge_1_closure' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `BravoLM10BaranyDiscXHalfN_Node1Verified.lean`: `'BravoLM10Barany.small_n_lower_bounds' does not depend on any axioms`
- `verify_barany_2609_discrepancy.c` (-O0, -O3): `THM1_THM3_EXACT_GRIDS: parallel_strip_pairs=6903 euler_triples=58602`
- `verify_bravo_lm10_barany_discx_half_n.c` (-O0, -O3): `ALL PASS`
- `verify_barany_2609_discrepancy_6zero.py` (-ISB, -ISBO): `THM3_EULER_LOWER_BOUND: all_arrangements_satisfy_4*disc_X>=n-6 PASS`
- `verify_bravo_lm10_barany_discx_half_n_6zero.py` (-ISB, -ISBO): `ALL PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25607536](https://doi.org/10.5281/zenodo.25607536) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25551322](https://doi.org/10.5281/zenodo.25551322) |

## Cite

```bibtex
@misc{jung25551321,
  author = {Jung, Henry Chan},
  title = {Exact Bounded-Cell Discrepancy and Sharper Crossing-Discrepancy Bounds for Planar Line Arrangements},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25607536}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
