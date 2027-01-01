# Map-free routing with one fatal vertex and maximum degree three

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2026-12-27 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25678750](https://doi.org/10.5281/zenodo.25678750) · [All versions: 10.5281/zenodo.24737947](https://doi.org/10.5281/zenodo.24737947) · [Zenodo record](https://zenodo.org/records/25678750)

**Keywords:** map-free routing, minimax survival, planar graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the map-free routing problem of Krišjānis Petručeņa, with one fatal vertex and maximum degree at most three, minimax survival is 1/2, 1/2, 2/5, and 1/3 on four, five, six, and seven vertices, respectively, with the same values under a planarity promise. Explicit planar distributions on graphs of orders nine, ten, and twelve give upper bounds of 17/58, 17/62, and 539/2224, respectively. Each equality pairs a policy that works on every instance of the given order with a distribution that limits every policy’s average survival. A Python checker evaluates the policies and distributions in exact rational arithmetic. Petručeņa’s size-independent bounds at these parameters are 1/12 and 1/2. Concatenating copies of the twelve-vertex planar distribution yields V(n, c, Δ) ≤ V_(pl)(n, c, 3) ≤ (539/2224)^(c) for all Δ ≥ 3, c ≥ 1, and n ≥ 11c + 1, strictly improving the 2^(−c) tree bound. We also highlight and verify that the maximum-degree-three hypothesis is essential: at maximum degree two, every connected graph is a path or cycle, so as proved in Petručeņa, V(n, c, 2) = V_(pl)(n, c, 2) = 1/2 for all c ≥ 1 and n ≥ c + 3, and the Δ = 3 bound first enters at order six in the 2/5 planar distribution. Relaxing Δ = 3 upward to arbitrary degree preserves the exact values V(4, 1, Δ) = 1/2, V(5, 1, Δ) = 1/2, and V(6, 1, Δ) = 2/5 across all unbounded-degree classes, while increasing the fatal count to c = 2 at Δ = 3 gives V(5, 2, 3) = V_(pl)(5, 2, 3) = 1/3, V(6, 2, 3) = V_(pl)(6, 2, 3) = 1/4, and V(5, 2, Δ) = V_(pl)(5, 2, Δ) = 1/3 for all Δ ≥ 3. At c = 3 fatal vertices and order six, degree three and unbounded degree separate: V(6, 3, 3) = V_(pl)(6, 3, 3) = 1/3 whereas V(6, 3, Δ) = V_(pl)(6, 3, Δ) = 1/4 for all Δ ≥ 4. Direct distributional Bellman replay on the nine concatenated pairs of the six-vertex planar distribution (n = 11, c = 2, Δ = 3) confirms exact best-response survival (2/5)² = 4/25. Extending to unbounded degree at (n = 6, c = 2) preserves V(6, 2, Δ) = V_(pl)(6, 2, Δ) = 1/4 for all Δ ≥ 3 (6,076 classes at Δ = 5, attained by a deterministic newest-incidence-first rule while RDFS drops to 1/9). At order seven with degree bound three, V(7, 3, 3) = V_(pl)(7, 3, 3) = 1/6 (7,954 classes), and a general single-safe-nonterminal theorem proves V(n, n − 3, Δ) = V_(pl)(n, n − 3, Δ) = 1/min (Δ, n − 2) for all n ≥ 4 and Δ ≥ 3, verified at (7, 4, 3) across 3,299 classes (1/3). Extending this to two safe nonterminals (c = n − 4), a general theorem proves V(n, n − 4, Δ) = V_(pl)(n, n − 4, Δ) = 1/min (Δ(Δ − 1), ⌊(n − 2)/2⌋⌈(n − 2)/2⌉) for all n ≥ 5 and Δ ≥ 3, settling unbounded-degree invariance V(7, 3, Δ) = 1/6 for all Δ ≥ 3 while separating the explicit policy π^(*) from RDFS (1/6 vs. 1/12 at (7, 3, 5)). Whether unrestricted routing guarantees a uniform improvement over 1/12 for all sufficiently large graphs remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_map-free-routing.pdf |  | `cafd65fc6add1564c66e61857bc5b27c5930af5b02294755518877bd56da140b` | [Zenodo](https://zenodo.org/records/25678750/files/Jung_2026_map-free-routing.pdf?download=1) |
| map-free-routing-reproduction-1.0.10.zip |  | `cb25f7c59ae299ee120b00b0b234feb81738b7ff67149af7cab6f8a591dad204` | [Zenodo](https://zenodo.org/records/25678750/files/map-free-routing-reproduction-1.0.10.zip?download=1) |

## Machine check before release

- `verify_deg2_collapse.py` (-ISB, -ISBO): `DEG2_COLLAPSE_PASS n4_inst=22 n5_inst=156 n6_inst=1200 n7_inst=10200 min_deg2=1_2 n6_dual_max_degs=[2, 3, 3]`
- `verify_hyp_ext_105.py` (-ISB, -ISBO): `HYP_EXT_105_PASS c2_n5=1_3(169,rdfs=1_3) c2_n6=1_4(1425,rdfs=1_6) unb_n5=1_2(350) unb_n6=2_5(4780)`
- `verify_hyp_ext_106.py` (-ISB, -ISBO): `HYP_EXT_106_PASS c2_n5_unb=1_3(294) c3_n6_d3=1_3(762) c3_n6_unb=1_4(3545) n11_concat=4_25(9)`
- `verify_hyp_ext_107.py` (-ISB, -ISBO): `HYP_EXT_107_PASS c2_n6_unb=1_4(rdfs=1_9,6076) c3_n7_d3=1_6(7954) c4_n7_d3=1_3(3299)`
- `verify_n5_exact.py` (-ISB, -ISBO): `N5_EXACT_PASS classes=212 policy_min=1_2 dual_upper=1_2 multi_sigs=3`
- `verify_n7_coverage.py` (-ISB, -ISBO): `ROUTING_N7_COVERAGE_PASS classes=6185 labelled=133182`
- `verify_routing_20261202.py` (-ISB, -ISBO): `ROUTING_PASS n4=1_2 n5_upper=1_2 n6=2_5 n7_witness=1_3(6185entries,rdfs1_8) n9=17_58 n10=17_62 n12=539_2224 square=29052`
- `verify_two_safe_v108.py` (-ISB, -ISBO): `TWO_SAFE_V108_PASS formula=208 trees=48 cls_6_2_5=6076 min_6_2_5=1/4 sep7_pi=1/6 sep7_rdfs=1/12 case2b_8=1/4 case2b_back`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2026-12-27 | [10.5281/zenodo.25678750](https://doi.org/10.5281/zenodo.25678750) |
| 1.0.9 | 2026-12-26 | [10.5281/zenodo.25658228](https://doi.org/10.5281/zenodo.25658228) |
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24980987](https://doi.org/10.5281/zenodo.24980987) |

## Cite

```bibtex
@misc{jung24737947,
  author = {Jung, Henry Chan},
  title = {Map-free routing with one fatal vertex and maximum degree three},
  year = {2026},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25678750}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
