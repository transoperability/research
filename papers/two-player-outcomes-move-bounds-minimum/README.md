# Two-Player Outcomes, Move Bounds, and Minimum Spread in Doubling Balancing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25821207](https://doi.org/10.5281/zenodo.25821207) · [All versions: 10.5281/zenodo.25821206](https://doi.org/10.5281/zenodo.25821206) · [Zenodo record](https://zenodo.org/records/25821207)

**Keywords:** doubling rule, fair balancing, impartial games, retrograde analysis, multiplicative order, combinatorial optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study three open problems on fair balancing under the doubling rule posed by Tom Freudenberg and Torben Schürenberg (arXiv:2612.34504v1 [math.CO; cs.DM; math.NT], December 21, 2026). First, for the impartial loopy two-player game (Open Problem 3), we give a complete closed-form retrograde classification for all k ≥ 4 and all even n ≥ 2: for k ≥ 5, |W| = 1 and |L| = 0 (all other fairable states are draws); for k = 4 and n = 2^(e), |L| = n − 1 and |W| = 2n − 3, proving that the board (7, 5, 3, 1) on (16, 4) is a draw. Second, for shortest solutions (Open Problem 1, non-equal fair balancing), we prove a positive-vessel halving lemma (O(log²N)), even-absorber binary absorption (O(klog²N)), and a universal (1, 2, N − 3) hub theorem for all odd N ≥ 7, giving constructive O(log²N) fair-balancing schedules for all N = 2^(m) + 1 (m ≥ 4 even) and N = 2^(m) + 3 (m ≥ 3). Third, for minimum reachable spread (Open Problem 4), we give a closed form for all k = 2 via 2-adic preperiod and multiplicative order ord_(m)(2), and present an independent reproof of the k ≥ 3 formula Δ^(*)(d) = G ⋅ δ(d̂) ∈ {0, G, 2G} previously published by DabbleLabs (December 25, 2026, Theorem S). A pure-Python verifier checks all 870 pairs (k = 2), 2,130 distributions (k = 3, 4, 5), ten retrograde boards, and infinite-family benchmarks with zero errors.

Open question. (1) Can every odd N ≥ 7 and balanced state (1, y₀, z₀) reach the hub (1, 2, N − 3) in O(log²N) forward moves? (2) What is the exact growth of |W(3n, 3)|, |L(3n, 3)|, and |D(3n, 3)| as n = 2^(e) → ∞?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| two-player-outcomes-move-bounds-minimum-reproduction-1.0.0.zip |  | `4852c18f0f5b35d6457bedad8b4b8cdd62c1ca5f1e315e836e77f2d3418ed788` | [Zenodo](https://zenodo.org/records/25821207/files/two-player-outcomes-move-bounds-minimum-reproduction-1.0.0.zip?download=1) |
| Jung_2026_two-player-outcomes-move-bounds-minimum.pdf |  | `c7b904fd7b79895a90ba3431ce97f895333f265e6beb1a86cdd0de793b7c0873` | [Zenodo](https://zenodo.org/records/25821207/files/Jung_2026_two-player-outcomes-move-bounds-minimum.pdf?download=1) |

## Machine check before release

- `verify_doubling_balancing.py` (-ISB, -ISBO): `DOUBLING_BALANCING_2612_34504_VERIFICATION=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821207](https://doi.org/10.5281/zenodo.25821207) |

## Cite

```bibtex
@misc{jung25821206,
  author = {Jung, Henry Chan},
  title = {Two-Player Outcomes, Move Bounds, and Minimum Spread in Doubling Balancing},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821207}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
