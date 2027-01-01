# Refuting Weighted k-Independence Bounds (k >= 20 and k >= 3) via Half-Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25824611](https://doi.org/10.5281/zenodo.25824611) · [All versions: 10.5281/zenodo.25824610](https://doi.org/10.5281/zenodo.25824610) · [Zenodo record](https://zenodo.org/records/25824611)

**Keywords:** k-independence, Caro-Wei bound, weighted independent set, half-graph, defective coloring, fractional chromatic number, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-independence, Caro--Wei bound

## Abstract

Building on Caro and Yuster’s unweighted k-independence bound (arXiv:2612.41282v1), we test the two canonical weighted generalizations WCW_(k) and STY_(k) (where k = 0 holds universally). Weighted stars exhibit a sharp discriminant dichotomy: no star violates WCW_(k) for k ∈ {1, 2} (universal validity for general graphs remains open), whereas stars refute WCW_(k) for all k ≥ 3 with supremum 4-2√(2)≈ 1.171573. Nested half-graphs H_(L) strictly surpass this bound (finite witness H₃(70; 91, 60, 59) achieves 1095064879/930469680 ≈ 1.176895; continuum Lambert-W limit C_(NH) ≈ 1.231961). For the asymmetric max -free STY_(k) bound, every weighted star is strictly positive for all k ≥ 1 and all real W > 0, yet nested half-graphs refute STY_(k) for all k ≥ 20 (k ∈ {1, …, 19} remains open). Finally, we prove sup {χ_(2, f)(G): G is 2-degenerate} = 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| refuting-weighted-k-independence-bounds-k-reproduction-1.0.0.zip |  | `af7604600460ec2b972df046e583cb1f260b28a0a538ca2457251289f3cc09f3` | [Zenodo](https://zenodo.org/records/25824611/files/refuting-weighted-k-independence-bounds-k-reproduction-1.0.0.zip?download=1) |
| Jung_2026_refuting-weighted-k-independence-bounds-k.pdf |  | `f64772c0fff29d9e04752ad83c6e3ab330105d9e6d1ae5b835e023a02aa0c96a` | [Zenodo](https://zenodo.org/records/25824611/files/Jung_2026_refuting-weighted-k-independence-bounds-k.pdf?download=1) |

## Machine check before release

- `verify_weighted_sty_halfgraph.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_weighted_sty_halfgraph.lean`: `'WeightedSty.t16_twodeg_fractional_defective_chromatic_to_3' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_weighted_sty_halfgraph.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25824611](https://doi.org/10.5281/zenodo.25824611) |

## Cite

```bibtex
@misc{jung25824610,
  author = {Jung, Henry Chan},
  title = {Refuting Weighted k-Independence Bounds (k >= 20 and k >= 3) via Half-Graphs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25824611}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
