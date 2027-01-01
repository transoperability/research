# Co-Scheduled Non-Crossing Gossip Trees, Strict Load Variation, and Tightened Crossing-Saving Caps

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25821466](https://doi.org/10.5281/zenodo.25821466) · [All versions: 10.5281/zenodo.25821465](https://doi.org/10.5281/zenodo.25821465) · [Zenodo record](https://zenodo.org/records/25821466)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, co-scheduled non-crossing gossip trees, strict load variation, tightened crossing-saving caps

## Abstract

We resolve the variation question of Open Problem 1 and sharpen the quantitative crossing-saving caps of Open Problem 2 in Banerjee (arXiv:2612.44551v1). First, by co-scheduling pairs of adjacent levels in Banerjee’s Gray-code binary tree with global interval-disjointness across all aligned copies, we prove the universal peak line-load bound ^*(T) ≤ (45)/(32) · 2^T / T (tight uniquely at T = 5), narrow the asymptotic leading constant from [1/2, 3] to liminf_(T → ∞)TΛ^(*)(T)/2^(T) ≤ 2/3 and limsup_(T → ∞)TΛ^(*)(T)/2^(T) ≤ 4/3, and show that Banerjee’s height-h tree has exact 1/3-gap congestion ⌊2^(h + 1)/3⌋. Second, combining non-crossing parity with exhaustive enumeration of the 14 non-crossing perfect matchings on 8 points yields Λ^(*)(1) = 1, Λ^(*)(2) = 2, Λ^(*)(3) = 3 (TΛ^(*)(T)/2^(T) = 1/2, 1, 9/8), whereas 14Λ^(*)(14)/2¹⁴ ≤ 63/64, proving strict variation with T. Third, combining asymmetric representative arrays with a convexity-tightened cut lower bound (δ + 6 → δ + 4) reduces the quantitative crossing-saving cap from 13 to 8 rounds on every square grid M ≥ 16 (7 for M ≥ 2²³) and from 14 to 10 rounds on every quarter-density board 16 ≤ a ≤ b.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_co-scheduled-non-crossing-gossip-trees.pdf |  | `9c6c67f8466ef765daaff644747fe809abea7bb112db4ec04085d0a4d7cc0b15` | [Zenodo](https://zenodo.org/records/25821466/files/Jung_2026_co-scheduled-non-crossing-gossip-trees.pdf?download=1) |
| co-scheduled-non-crossing-gossip-trees-reproduction-1.0.0.zip |  | `095d8eb705f4a13103d5d5f26980be89a9c40f9aea3abae667b8530e03ffe1f4` | [Zenodo](https://zenodo.org/records/25821466/files/co-scheduled-non-crossing-gossip-trees-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_noncrossing_gossip_line_load.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED total=99`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821466](https://doi.org/10.5281/zenodo.25821466) |

## Cite

```bibtex
@misc{jung25821465,
  author = {Jung, Henry Chan},
  title = {Co-Scheduled Non-Crossing Gossip Trees, Strict Load Variation, and Tightened Crossing-Saving Caps},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821466}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
