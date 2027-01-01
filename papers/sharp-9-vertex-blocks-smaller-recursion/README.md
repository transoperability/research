# Sharp 9-Vertex Blocks and Smaller Recursion Exponent for Diameter-2 List 3-Colouring

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25830890](https://doi.org/10.5281/zenodo.25830890) · [All versions: 10.5281/zenodo.25819822](https://doi.org/10.5281/zenodo.25819822) · [Zenodo record](https://zenodo.org/records/25830890)

**Keywords:** diameter-2 graphs, list 3-colouring, 9-vertex block, walk-grid superposition, recursion exponent, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Chaplick, Davies, Fiala, Kutner, Mestel, Paulusma, and Rzążewski (arXiv:2612.40639v1) resolved List 3-Colouring (and hence 3-Colouring) on graphs of diameter at most 2 in polynomial time, closing Paulusma Open Problem 6 via forbidden-assignment recursion over s-element vertex sets (s = 5,184 = 36 ⋅ 12²). Working strictly inside their forbidden-assignment and quotient-contraction framework (without reaching a modest constant exponent or eliminating all-s-set recursion), we establish four quantitative reductions: (1) a sharp 9-vertex overlapping block K = (e₁, e₂, e₃, v₀, …, v₅) (replacing the disjoint 12-vertex block of Corollary 8) preserves η_(t)/η compatibility and all 5³ = 125 Lemma 7(c) failure-mode triples, and is minimum among designs with three distinct outer vertices e₁, e₂, e₃ ∉ V; (2) a 3-in-1 superposed walk-grid 𝒰(a, b) with 5 starter vertices (included in s) yields s = 581 at (5, 8) and s = 1,715 at (12, 12) for exact √(n) contraction; (3) a depth-2 superposed grid compresses exact √(n) contraction to s = 1,284 (4.04× below 5,184) and the smallest branching ratio among the benchmark configurations tabulated to 12,528/5 = 2,505.6; (4) exact decoupled recurrence induction yields total exponent E = max (4s, ⌈s/(1 − α)⌉) = 3,280 at s = 820, α = 11/15 (12.64× below the authors’ reconstructed coupled baseline 2C = 8s = 41,472).

Open question. Open problems. (1) Does there exist a finite ν-DAG w(x, C) over diameter-2 graphs admitting both constant forcing η_(t) and exact 2-colour separation η_(id), collapsing the 2D array to 1D and reducing s below 100? (2) Can Lemma 5’s β(s) = 4s loop be replaced by O(n^(2s + O(1))) amortized elimination, or can all-s-set recursion be bypassed entirely?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-9-vertex-blocks-smaller-recursion-reproduction-1.0.1.zip |  | `a799f5e304462b373046299e0204a07465bc8696c2d23a9e699d386d2b2570ab` | [Zenodo](https://zenodo.org/records/25830890/files/sharp-9-vertex-blocks-smaller-recursion-reproduction-1.0.1.zip?download=1) |
| Jung_2026_sharp-9-vertex-blocks-smaller-recursion.pdf |  | `29518c035d9e1e2a53cf1f9dc0b8f98e073584a23e1501e7ba0ac99e0c814216` | [Zenodo](https://zenodo.org/records/25830890/files/Jung_2026_sharp-9-vertex-blocks-smaller-recursion.pdf?download=1) |

## Machine check before release

- `ChaplickDiam2ExponentCrush20261227.lean`: `'ChaplickDiam2Crush.t16_mutant_contrasts' depends on axioms: [propext, Quot.sound]`
- `verify_chaplick_2612_40639_diam2_3col.c` (-O0, -O3): `VERIFY_ALL_PASS=1`
- `verify_chaplick_2612_40639_diam2_3col.py` (-ISB, -ISBO): `VERIFY_ALL_PASS=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25830890](https://doi.org/10.5281/zenodo.25830890) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25819823](https://doi.org/10.5281/zenodo.25819823) |

## Cite

```bibtex
@misc{jung25819822,
  author = {Jung, Henry Chan},
  title = {Sharp 9-Vertex Blocks and Smaller Recursion Exponent for Diameter-2 List 3-Colouring},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25830890}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
