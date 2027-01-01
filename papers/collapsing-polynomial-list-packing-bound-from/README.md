# Collapsing the polynomial list packing bound from k^(33) to O(k^(19)(ln k)^4)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25842226](https://doi.org/10.5281/zenodo.25842226) · [All versions: 10.5281/zenodo.25842225](https://doi.org/10.5281/zenodo.25842225) · [Zenodo record](https://zenodo.org/records/25842226)

**Keywords:** list packing, choice number, Lovasz Local Lemma, graph coloring, B2AGI, Transoperability, Theory of Transoperability, ToT, Lov\'asz Local Lemma, edge partition

## Abstract

We optimize every stage of Xin Zhang’s five-lemma polynomial bound χ_(ℓ)^(⋆)(G) ≤ max {k, 21}³³ (arXiv:2612.45165v1) for the list packing number in terms of the choice number k = χ_(ℓ)(G). Six independent structural tightenings collapse the exponent by 14 full powers of k and remove the k ≥ 21 threshold for the self-contained bound: χ_(ℓ)^(⋆)(G) = 1 (k = 1), χ_(ℓ)^(⋆)(G) ≤ 4 (k = 2), and χ_(ℓ)^(⋆)(G) ≤ (4096e² + o(1))k¹⁹(ln k)⁴ for all k ≥ 3 (and asymptotically (256e² + o(1))k¹⁹(ln k)⁴ for k ≥ k₀ via Saxton–Thomason). We prove exact Erdős–Rubin–Taylor sharpness of the edge-partition parameter ln L = (k − 1)ln k via K_(k, k^(k) − 1), and show by exact 9-factor additive degree accounting that 19 is the exact algebraic floor of Zhang’s two-stage sequential exchange architecture.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_collapsing-polynomial-list-packing-bound-from.pdf |  | `8ae4bf271d782d84dd6669cd68af4f9dab585b7551d7e60ebe9189352d7f21c3` | [Zenodo](https://zenodo.org/records/25842226/files/Jung_2026_collapsing-polynomial-list-packing-bound-from.pdf?download=1) |
| collapsing-polynomial-list-packing-bound-from-reproduction-1.0.0.zip |  | `fdd9bbd27026ed075b1478b2d02171a0121576ff0c98d9ef8ff03ab5b942e074` | [Zenodo](https://zenodo.org/records/25842226/files/collapsing-polynomial-list-packing-bound-from-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_list_packing_exponent_collapse.py` (-ISB, -ISBO): `ALL_6_BLOCKS_PASS ZHANG_2612_45165_LIST_PACKING_COLLAPSE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25842226](https://doi.org/10.5281/zenodo.25842226) |

## Cite

```bibtex
@misc{jung25842225,
  author = {Jung, Henry Chan},
  title = {Collapsing the polynomial list packing bound from k^(33) to O(k^(19)(ln k)^4)},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25842226}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
