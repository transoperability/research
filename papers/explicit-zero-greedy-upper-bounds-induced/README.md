# Explicit Zero-Greedy Upper Bounds on Induced Poset Saturation of N^+

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25824934](https://doi.org/10.5281/zenodo.25824934) · [All versions: 10.5281/zenodo.25824933](https://doi.org/10.5281/zenodo.25824933) · [Zenodo record](https://zenodo.org/records/25824934)

**Keywords:** induced poset saturation, camel poset, N+, extremal combinatorics, zero-greedy construction, midpoint grid, B2AGI, Transoperability, Theory of Transoperability, ToT, $\mathcalN^+$

## Abstract

For a finite poset 𝒫 and integer n ≥ 1, the induced saturation number sat^(*)(n, 𝒫) is the minimum cardinality of a maximal induced 𝒫-free family ℱ ⊆ 2^([n]) (distinct from non-induced saturation sat). We consider the 5-point poset 𝒩⁺ (“the camel”), defined on {a, b, c, X, Y} by the Hasse cover relations X > a, X > b, X > c, and Y > c, studied by Maria-Romina Ivan and Sean Jaffe (arXiv:2612.44961v1; math.CO). Because no matching lower bound beyond the general 2√(n) bound of Freschi et al. (2023) is proved here, all results below are explicit upper-bound improvements on sat^(*)(n, 𝒩⁺), not exact determinations of sat^(*). We construct explicit zero-greedy closed-form induced 𝒩⁺-saturated families for every n ≥ 12 (k = ⌊√(n-3)⌋ ≥ 3, 0 ≤ r ≤ 2k) by: (1) proving an explicit disjoint 2-regular cover E₁ ∪ E₂ of the k × k cyclic grid for both odd and even k; (2) proving three exact structural obstructions (lower-chain collapse, dual anchor exclusion, and cross-sector anchor separation); (3) establishing the exact cardinality 6k+8+∑_p(2c_1(p)+5c_2(p)) ≤ 21k+8 ≤ 21√(n-3)+8 universally (14.3× leading-constant gain over 300k) and 6k + 8 + 6r ≤ 12k + 8 on the lower half (25.0× gain); and (4) constructing a rectangular k × (k + 1) midpoint family of exact size 8k + 10 at n = k(k + 1) + 3 (37.5× gain).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_explicit-zero-greedy-upper-bounds-induced.pdf |  | `5714e8b8cdc493261453b2f698b4450a738bec43ad95f401c25b5e03e28b03dd` | [Zenodo](https://zenodo.org/records/25824934/files/Jung_2026_explicit-zero-greedy-upper-bounds-induced.pdf?download=1) |
| explicit-zero-greedy-upper-bounds-induced-reproduction-1.0.0.zip |  | `c8adc7bec1c34ebef8cddfe22fb26ac3f58c9249225fdee83dd7b72beb800509` | [Zenodo](https://zenodo.org/records/25824934/files/explicit-zero-greedy-upper-bounds-induced-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_nplus_poset_saturation_sharp.c` (-O0, -O3): `ALL_PASS_NPLUS_2612_44961`
- `verify_nplus_poset_saturation_sharp.lean`: `'NPlusPosetSaturationSharp.all_n_ge_12_grid_decomposition' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_nplus_poset_saturation_sharp.py` (-ISB, -ISBO): `ALL_PASS_NPLUS_2612_44961`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25824934](https://doi.org/10.5281/zenodo.25824934) |

## Cite

```bibtex
@misc{jung25824933,
  author = {Jung, Henry Chan},
  title = {Explicit Zero-Greedy Upper Bounds on Induced Poset Saturation of N^+},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25824934}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
