# The sharp attached-path threshold in two-fault zero forcing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.13 · 2026-12-25 · Preprint · 22 pages

[Version DOI: 10.5281/zenodo.25613439](https://doi.org/10.5281/zenodo.25613439) · [All versions: 10.5281/zenodo.24866796](https://doi.org/10.5281/zenodo.24866796) · [Zenodo record](https://zenodo.org/records/25613439) · [한국어](README_KO.md)

**Keywords:** fault-tolerant zero forcing, forts, attached paths, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Zero forcing becomes harder when seeds may be lost. When a path is attached between two vertices of an exterior graph, the fault-tolerant forcing number can change with the number of internal vertices, and the attached-path stabilization theorem says it stops changing once there are 2k + 1 of them for k seed losses. We show the bound is sharp for every k ≥ 1, with minimum-order witnesses at k = 2 and k = 3. At k = 2, a seven-vertex exterior has two-fault-tolerant zero forcing number 8 with four internal vertices and 9 with five, six or seven, so four internal vertices cannot suffice. An explicit partition of the five-vertex path extension into three pairwise disjoint forts gives a direct, computer-free lower bound Z₂(G₅) ≥ 9, contrasting with the four-vertex extension where the corresponding forts overlap and an eight-seed set survives any two losses. A deletion recurrence and an independent minimization over inclusion-minimal forts agree at all four lengths. Exhaustive enumeration shows that seven is the smallest exterior order with a two-loss witness, yielding 42 distinguishing classes (34 with (8, 9) and 8 with (9, 10)), among which our example is the unique eight-edge witness. For three seed losses, exhaustive sweeps through order seven find no difference between six and seven internal vertices, whereas an eight-vertex, nine-edge exterior achieves Z₃(G₆^(′)) = 11 and Z₃(G₇^(′)) = Z₃(G₈^(′)) = 12 via an analogous partition of V(G₇^(′)) into three pairwise disjoint forts. Thus eight is the minimum exterior order for a three-loss witness, and 2k + 1 is sharp at k = 3 as well. For four seed losses, a ten-vertex, eleven-edge exterior achieves Z₄(G₈^(″)) = 15 and Z₄(G₉^(″)) = Z₄(G₁₀^(″)) = 16, showing that 2k + 1 is sharp at k = 4 as well. Finally, extending the eight-vertex exterior by a pendant path of 2(k − 3) vertices yields a (2k + 2)-vertex family Q^((k)) proving the exact identities Z_(k)(G_(2k)^((k))) = 4k − 1 < 4k = Z_(k)(G_(2k + 1)^((k))) for every integer k ≥ 3, which establishes that the attached-path threshold 2k + 1 is sharp for every k ≥ 1. Moreover, we determine the complete five-regime profile of Z_(k)(G_(r)^((k))) across all path lengths r ≥ 0 for every k ≥ 3: Z_(k)(G_(r)^((k))) = +∞ for 0 ≤ r ≤ 2k − 3, Z_(k)(G_(2k − 2)^((k))) = 4k − 1, Z_(k)(G_(2k − 1)^((k))) = 4k, Z_(k)(G_(2k)^((k))) = 4k − 1, and Z_(k)(G_(r)^((k))) = 4k for all r ≥ 2k + 1, revealing a persistent parity oscillation (4k − 1, 4k, 4k − 1, 4k) just below stabilization. Furthermore, we classify every minimum-size k-fault-tolerant seed set S = V(G_(r)^((k))) X across the three finite regimes below stabilization: X ranges over the 3 singletons in {0, 1, 6} at r = 2k − 2, over the k + 2 singletons in {0, 1, 6, p₂, p₄, …, p_(2k − 2)} at r = 2k − 1, and collapses to the unique triple X = {0, 1, 7} at r = 2k. Finally, we show that for any nonnegative vertex weights w, the minimum weighted fort min_(F ≠ ⌀ fort)∑_(v ∈ F)w(v) on G_(r)^((k)) is computable in O(k + r) arithmetic operations via bounded-state chain dynamic programming. Finally, we prove cross-fault universality of the single (2k + 2)-vertex exterior Q^((k)): it simultaneously witnesses sharpness of the 2j + 1 attached-path threshold for every fault level 1 ≤ j ≤ k (achieving Z₁(G₂^((k))) = 5 < 6 = Z₁(G_(r)^((k))) for r ≥ 3, Z₂(G₄^((k))) = 8 < 9 = Z₂(G_(r)^((k))) for r ≥ 5, and the full five-regime profile with values (+∞, 4j − 1, 4j, 4j − 1, 4j) for every 3 ≤ j ≤ k), and collapses to Z_(j)(G_(r)^((k))) = +∞ for all j ≥ k + 1 and r ≥ 0. Furthermore, we classify every minimum-size j-fault-tolerant seed set S = V(G_(r)^((k))) (X_(A) ⊔ X_(ext)) across all 3 ≤ j ≤ k and r ∈ {2j − 2, 2j − 1, 2j}: setting s:= k − j, X_(A) ⊆ L ranges over the C(2k − j − 3, 2(k − j)) disjoint monotone-pair sets _i=1^s _2a_i, v_2b_i+1 (0 ≤ a₁ ≤ b₁ < … < a_(s) ≤ b_(s) ≤ k − 4) independently of X_(ext), while X_(ext) ranges over {{0}, {1}, {6}}, {{0}, {1}, {6}, p₂, …, p_(2j − 2)}, and {{0, 1, 7}}, yielding exact optimal-fibre cardinalities 3C(2k − j − 3, 2(k − j)), (j + 2)C(2k − j − 3, 2(k − j)), and C(2k − j − 3, 2(k − j)), respectively.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| two-fault-attached-path-threshold-reproduction-1.0.13.zip | 311,508 | `9b64a2b603531f5751c862cbb6a0f81e321fd74a23dd6e0209c2bffe3e61cab5` | [Zenodo](https://zenodo.org/records/25613439/files/two-fault-attached-path-threshold-reproduction-1.0.13.zip?download=1) |
| [Jung_2026_two-fault-attached-path-threshold.pdf](Jung_2026_two-fault-attached-path-threshold.pdf) | 220,215 | `31d4c491b5382eecb2682431c6ab7b1993e43dec6df84736c83453770d175948` | [Zenodo](https://zenodo.org/records/25613439/files/Jung_2026_two-fault-attached-path-threshold.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `fzf.c` (-O0, -O3): `e=44148 Z(r=4)=8 wit=1980  Z(r=5)=9 wit=1019`
- `indep_check.py` (-ISB, -ISBO): `FORT_WITNESS_PASS`
- `verify.py` (-ISB, -ISBO): `FZF_WITNESS_REPLAY_PASS`
- `verify_all_k_sharpness.py` (-ISB, -ISBO): `ALL_K_SHARPNESS_PASS g2k_exact_range=3..7 k_fort_range=3..7 fort_families=15 survival_range=3..5 survival_checks=6 neg_c`
- `verify_cross_fault_seed_rigidity_v111.py` (-ISB, -ISBO): `CROSS_FAULT_SEED_RIGIDITY_V111_PASS`
- `verify_cross_fault_universality_v110.py` (-ISB, -ISBO): `CROSS_FAULT_UNIVERSALITY_PASS above_k=128 low_j=80 mid_infeas=100 mid_regimes=60 k3_exhaustive=24 neg_ctrl=3`
- `verify_k3_sharpness.py` (-ISB, -ISBO): `K3_SHARPNESS_PASS`
- `verify_k4_sharpness.py` (-ISB, -ISBO): `K4_SHARPNESS_PASS`
- `verify_nonmonotone_profile_v107.py` (-ISB, -ISBO): `NONMONOTONE_PROFILE_PASS infeasible=40 r_2km2=5 r_2km1=5 controls=2 fort_path_ce=1`
- `verify_seed_rigidity_dp_v109.py` (-ISB, -ISBO): `SEED_RIGIDITY_DP_PASS dp_vs_brute=90 rigidity_k3_to_8=6 forts_k3_to_25=690 neg_ctrl=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.13 | 2026-12-25 | [10.5281/zenodo.25613439](https://doi.org/10.5281/zenodo.25613439) |
| 1.0.12 | 2026-12-24 | [10.5281/zenodo.25572766](https://doi.org/10.5281/zenodo.25572766) |
| 1.0.8 | 2026-12-23 | [10.5281/zenodo.25548720](https://doi.org/10.5281/zenodo.25548720) |
| 1.0.7 | 2026-12-16 | [10.5281/zenodo.25270430](https://doi.org/10.5281/zenodo.25270430) |
| 1.0.6 | 2026-12-16 | [10.5281/zenodo.25266509](https://doi.org/10.5281/zenodo.25266509) |

## Cite

```bibtex
@misc{jung24866796,
  author = {Jung, Henry Chan},
  title = {The sharp attached-path threshold in two-fault zero forcing},
  year = {2026},
  version = {1.0.13},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25613439}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
