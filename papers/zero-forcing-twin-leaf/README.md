# Zero forcing under twin-leaf deletion and isolated-star removal

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.13 · 2026-12-29 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25723231](https://doi.org/10.5281/zenodo.25723231) · [All versions: 10.5281/zenodo.24814297](https://doi.org/10.5281/zenodo.24814297) · [Zenodo record](https://zenodo.org/records/25723231) · [한국어](README_KO.md)

**Keywords:** zero forcing, graph reductions, twin leaves, star components, degree-2 contraction, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the zero forcing number of the AIM Minimum Rank–Special Graphs Work Group, deleting k − 2 of the k ≥ 3 leaf neighbors of a vertex with a non-leaf neighbor lowers the number by k − 2, and removing a star component K_(1, k) lowers it by max {1, k − 1} for every k ≥ 0. Extending the star rule to k ∈ {0, 1} handles isolated vertices and isolated edges produced by contraction, increasing the reduced share of 560 sampled graphs on four to ten vertices from 275 to 424 on the archived seed-42 integer sampler while preserving exactness. When combined with Owens’s guarded degree-two contraction (min {deg (a), deg (b)} ≤ 2), we prove that the degree-two guard is sharp: for every t ≥ 3, contracting one degree-two vertex of K_(2, t) drops the zero forcing number from t to t − 1, and exhaustive enumeration over all 1096 labeled graphs on 3 ≤ n ≤ 5 vertices shows that K_(2, 3) is the unique smallest counterexample. On acyclic and bridge-separated graphs, we further prove that the symmetric double broom D_(t, 1, t) (t ≥ 2) drops from 2t − 1 to 2t − 2 under unguarded contraction of its central degree-two cut-vertex, and that D_(2, 1, 2) (n = 7) is the unique smallest tree and smallest cut-vertex counterexample (confirmed across all 9516 degree-two cut-vertex instances on n ≤ 6). Conversely, giving a self-contained proof of the reverse form of Owens’s subdivision bound, contracting any degree-two vertex v with nonadjacent neighbors satisfies Z(G) − 1 ≤ Z(G/v) ≤ Z(G), so Z(G) − Z(G/v) ∈ {0, 1} is the exact possible gap and k sequential unguarded contractions can drop Z by at most k without ever increasing it. Lean 4 checks the forcing-set transformations for twin-leaf deletion and k ≥ 2 star removal, while pure-integer Python verifiers confirm 11189 reduction and sharpness checks together with all 31731 degree-two nonadjacent-neighbor instances on 3 ≤ n ≤ 6 vertices (29661 with gap 0, 2070 with gap 1, and 0 violations). Completing the degree-two classification to adjacent neighbors (uw ∈ E(G), a triangle ear), we strengthen the upper bound of the vertex-spread inequality −1 ≤ Z(G) − Z(G − v) ≤ 1 of Edholm et al. (see also Row) to Z(G) − 1 ≤ Z(G − v) ≤ Z(G) unconditionally, with both outcomes sharp across multi-step reductions. Finally, for unguarded deletion of any degree-two vertex with nonadjacent neighbors (uw ∉ E(G)), we give a self-contained proof recovering the sharp vertex-spread bounds Z(G) − 1 ≤ Z(G − v) ≤ Z(G) + 1 (attaining −1, 0, and +1 across 10,332, 12,960, and 8,439 of the 31,731 instances on 3 ≤ n ≤ 6 vertices, with 0 violations) and multi-step sharpness Z(G) − k ≤ Z(G_(k)) ≤ Z(G) + k.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_zero-forcing-twin-leaf.pdf |  | `43e2c5421ba222d0238e4bda474a9b566fc86a08aec9fce7c4ded2d3ed26746f` | [Zenodo](https://zenodo.org/records/25723231/files/Jung_2026_zero-forcing-twin-leaf.pdf?download=1) |
| zero-forcing-twin-leaf-reproduction-1.0.13.zip |  | `707bfe267d4ddf29fca981526b9cdb766f1413d332c05e7566b04e3c3ee0bf20` | [Zenodo](https://zenodo.org/records/25723231/files/zero-forcing-twin-leaf-reproduction-1.0.13.zip?download=1) |

## Machine check before release

- `ZeroForcingTwinLeaf.lean`: `'ZeroForcingTwinLeaf.isolated_star_zf_backward' depends on axioms: [propext, Quot.sound]`
- `verify_contraction_bounds.py` (-ISB, -ISBO): `CONTRACTION_BOUNDS_PASS exhaustive_n3_n6=31731 drop0=29661 drop1=2070 violations=0 multistep_k2_drop=2 neg_ctrl_k23=1`
- `verify_nonadjacent_deg2_deletion.py` (-ISB, -ISBO): `NONADJ_DEG2_DEL_PASS total=31731 drop1=10332 stay0=12960 inc1=8439 violations=0 single_sharp=3 multistep_sharp=2`
- `verify_triangle_ear_bounds.py` (-ISB, -ISBO): `TRIANGLE_EAR_PASS total=31731 drop1=10509 stay0=21222 violations=0 multistep_sharp=2 neg_ctrl=1`
- `verify_zero_forcing_reductions.py` (-ISB, -ISBO): `ALL_PASS: 8 benchmarks + 560/560 random graphs (424 reduced) + 1096 exhaustive + 4 K_2_t + 4 D_t_1_t + 9516 cut_deg2; ch`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.13 | 2026-12-29 | [10.5281/zenodo.25723231](https://doi.org/10.5281/zenodo.25723231) |
| 1.0.12 | 2026-12-28 | [10.5281/zenodo.25708170](https://doi.org/10.5281/zenodo.25708170) |
| 1.0.11 | 2026-12-28 | [10.5281/zenodo.25697427](https://doi.org/10.5281/zenodo.25697427) |
| 1.0.10 | 2026-12-28 | [10.5281/zenodo.25693016](https://doi.org/10.5281/zenodo.25693016) |
| 1.0.9 | 2026-12-27 | [10.5281/zenodo.25688312](https://doi.org/10.5281/zenodo.25688312) |
| 1.0.8 | 2026-12-27 | [10.5281/zenodo.25682560](https://doi.org/10.5281/zenodo.25682560) |
| 1.0.7 | 2026-12-27 | [10.5281/zenodo.25673221](https://doi.org/10.5281/zenodo.25673221) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24985269](https://doi.org/10.5281/zenodo.24985269) |

## Cite

```bibtex
@misc{jung24814297,
  author = {Jung, Henry Chan},
  title = {Zero forcing under twin-leaf deletion and isolated-star removal},
  year = {2026},
  version = {1.0.13},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25723231}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
