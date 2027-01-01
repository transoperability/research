# Pentagonal Projection Volumes: Equality Cases and Minkowski Deformations

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25439930](https://doi.org/10.5281/zenodo.25439930) · [All versions: 10.5281/zenodo.25387505](https://doi.org/10.5281/zenodo.25387505) · [Zenodo record](https://zenodo.org/records/25439930)

**Keywords:** coordinate projection volumes, pentagonal projection volumes, Minkowski deformations, Lorentzian matrices, mixed volumes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a compact convex body K ⊂ ℝ⁵, let E_(i) = P_(i, i + 1)(K) and D_(i) = P_(i, i + 2)(K) (i ∈ ℤ₅) denote the 3-dimensional coordinate projection volumes along the 5-cycle edges and diagonals, with normalized pentagonal ratios T_(i) = E_(i)D_(i + 2)/(D_(i)D_(i − 1)). While the Lorentzian condition allows a common cyclic ratio up to ^2 = (3+√(5))/2 ≈ 2.618, the cyclic 4-simplex S attains exactly T_(i) = 2. We ask which Minkowski deformations K_(t) = S + tB can lift all five ratios strictly above 2. We first prove an exact first- and second-order deformation barrier around S (): the functional G(t) = 2∑D_(j)(K_(t)) − ∑E_(j)(K_(t)) satisfies G(0) = 0, G^(′)(0) ≥ 0, and G^(′)(0) = 0 ⇒ G^(″)(0) ≥ 0, with simultaneous vanishing if and only if B is a point or, after translation and positive scaling, B lies in the 7-vertex bipyramid H = conv(S, 0, (1)/(3)1) and meets all ten edges of S—collapsing every 3-projection to the exact cubic V(K_(t)) = (1 + 3t + 3t²)V(S) + t³V(B). Second, we prove min_(i)T_(i) ≤ 2 across three progressively broader families inside H: (i) equal-axis long-contact models, (ii) paired-axis and arbitrary fixed-(A, C)-slice models via a four-surplus global cancellation bound overcoming an explicit asymmetric pair-dominance barrier, and (iii) an axis-swap conditional maximality family with four independent axis lengths, varying (A, C)-layers, and mixed-sign height shifts, together with a quantitative nonlinear-height error bound f₁(B) + f₄(B) − e₂(B) ≤ min (a, b)min (c, d)ε. All structural claims, barriers, and 5-dimensional realizations are certified by six pure-rational Python verifiers with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| pentagonal-projection-volumes-equality-cases-minkowski-reproduction-1.0.1.zip |  | `6360148faf33c8640f8f5510ec560c8d7006d00918518d16378b118a690d3762` | [Zenodo](https://zenodo.org/records/25439930/files/pentagonal-projection-volumes-equality-cases-minkowski-reproduction-1.0.1.zip?download=1) |
| Jung_2026_pentagonal-projection-volumes-equality-cases-minkowski.pdf |  | `47e0ce3a17e48372de5a30189c1e7cd5da9d98e705fc82fab7bf4ce42083371e` | [Zenodo](https://zenodo.org/records/25439930/files/Jung_2026_pentagonal-projection-volumes-equality-cases-minkowski.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_01_minkowski_barrier.py` (-ISB, -ISBO): `E_edges=8 D_edges=6 edge_ratio=2 Z5_match=OK 7_Minkowski_polys=EXACT`
- `verify_02_vertex_deficits_cap.py` (-ISB, -ISBO): `WEIGHTED_HULL=404 ALL5_D=13/12>=5/6 ALL5_W=65/96>=5/144 ALL5_T=49/26<2`
- `verify_03_long_axis_cancellation.py` (-ISB, -ISBO): `5D_ASYM_LAM=(3/2,1/2^4) ADDITIVE=EXACT W36=10715/512 MIN_T=20097/15625<2`
- `verify_04_asym_axis_barrier.py` (-ISB, -ISBO): `AXES=(1/4,1/4,1,1) LOSS=4 PAIR04=(0,8) PAIR13=(60,0) TOT=68 W=167/6144 MIN_T=253125/130304`
- `verify_05_slice_four_surplus.py` (-ISB, -ISBO): `CASE1_HULL=174 CASE2_HULL=400 UNPATCHED_GAP_CONFIRMED=YES FOUR_SURPLUS_PROOF=EXACT`
- `verify_06_axis_swap_maximality.py` (-ISB, -ISBO): `SEC4_5D_EXACT=PASS SEC2_CASES=60(MIXED_S=8) SEC3_CASES=80`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25439930](https://doi.org/10.5281/zenodo.25439930) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25387506](https://doi.org/10.5281/zenodo.25387506) |

## Cite

```bibtex
@misc{jung25387505,
  author = {Jung, Henry Chan},
  title = {Pentagonal Projection Volumes: Equality Cases and Minkowski Deformations},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25439930}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
