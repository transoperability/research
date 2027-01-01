# A Larger Explicit Exponent for the VC Dimension of Unit-Cube Graph Balls via Mixed-Radix Sorting Rounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25682698](https://doi.org/10.5281/zenodo.25682698) · [All versions: 10.5281/zenodo.25616553](https://doi.org/10.5281/zenodo.25616553) · [Zenodo record](https://zenodo.org/records/25682698)

**Keywords:** unit cube graphs, VC dimension, mixed-radix sorting, geometric intersection graphs, graph balls, axis-parallel cubes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Chan, Gao, Le, and Zheng (arXiv:2612.24967v1) proved that the VC dimension of graph-distance-r balls in 3-dimensional unit-cube intersection graphs lies between 2^(Ω(r)) (Theorem 1.3) and 2^(O(r)) (Theorem 1.2, proved as Theorem 3.7), with an explicit lower bound of 2^((r − 2)/8) for r = 8L + 2 (Theorem 4.3). Because their abstract notes that these bounds match up to a constant factor in the exponent, improving the explicit constant is a refinement rather than the resolution of a stated open question. Replacing their binary 9-layer sorting block (eq. (1)) with a mixed-radix M_(t)-ary sorting round using n_(t) jump steps and two swap steps raises the explicit 3-dimensional exponent from 1/8 = 0.125 to (log₂3)/7 ≈ 0.2264 (a ratio of 1.81× relative to their explicit constant 1/8, not to the unspecified upper-bound constant). Choosing a final radix in {4, …, 10} yields VC₃(r) ≥ ⌈3^(r/7)⌉ for 7 ≤ r ≤ 13 and VC₃(r) ≥ (10/9) ⋅ 3^(r/7) for all r ≥ 14; a radius-padding lemma () lifts the constant to 4/3^(8/7) ≈ 1.1397 for all r ≥ 15 (at r = 14 the schedule [10] attains d = 10 = (10/9) ⋅ 3^(14/7); the exact value of VC₃(14) is not determined here). Sorting simultaneously along all D − 2 auxiliary axes extends the lower bound to VC_(D)(7L) ≥ 3^((D − 2)L) in dimension D ≥ 4 (with no D ≥ 4 upper bound proved here). We also record an elementary r = 1 witness giving VC_(D)(1) ≥ D + 1 for D ≥ 3. An independent exact-rational Python checker constructs the unit cubes from geometry alone and verifies all 2^(d) ball traces by BFS on 12 instances with ground-set size up to d = 9 (30,473 vertices in 3D and 14,345 vertices in 4D).

Open question. Open: What is the true asymptotic constant c_3 = _r→∞ (1)/(r)log_2 VC_3(r) (and its upper-bound counterpart), and does a 2^(O(r)) upper bound hold for D ≥ 4? Start here: Test whether a single-round 3D gadget can place M = 4 colors in a 2 × 2 grid in the (y, z)-plane—with y carrying both the lane and the −a_(t) locking offset—using fewer than 4 jump layers, using build and adjacency in …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_larger-explicit-exponent-vc-dimension-unit.pdf |  | `433b02849047f0443db6b682665aabd9a4e0681db0cd814bd597db01122fe373` | [Zenodo](https://zenodo.org/records/25682698/files/Jung_2026_larger-explicit-exponent-vc-dimension-unit.pdf?download=1) |
| larger-explicit-exponent-vc-dimension-unit-reproduction-1.0.4.zip |  | `dbcb9c23ad9ed2e4b5e00712a54899e3f24febdf53842bbc8e29d1fb1b6d020c` | [Zenodo](https://zenodo.org/records/25682698/files/larger-explicit-exponent-vc-dimension-unit-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `check_independent_cube_vc.mutations.out`, `check_independent_cube_vc.out`, `check_independent_cube_vc.py`, `unit-cube-vc-mixed-radix.tex`, `unit_cube_vc.lean`, `unit_cube_vc.lean.out`, `verify_unit_cube_vc.c`, `verify_unit_cube_vc.c.out` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `unit_cube_vc.lean`: `'ChanGaoLeZheng2612.thm16_small_r_exact_shattering_r1_d4' depends on axioms: [propext]`
- `verify_unit_cube_vc.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_cube_vc.py` (-ISB, -ISBO): `SUMMARY fails=0`
- `verify_unit_cube_vc.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25682698](https://doi.org/10.5281/zenodo.25682698) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25664928](https://doi.org/10.5281/zenodo.25664928) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25643987](https://doi.org/10.5281/zenodo.25643987) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25631552](https://doi.org/10.5281/zenodo.25631552) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616554](https://doi.org/10.5281/zenodo.25616554) |

## Cite

```bibtex
@misc{jung25616553,
  author = {Jung, Henry Chan},
  title = {A Larger Explicit Exponent for the VC Dimension of Unit-Cube Graph Balls via Mixed-Radix Sorting Rounds},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25682698}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
