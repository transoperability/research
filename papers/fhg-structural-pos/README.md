# Structural Parameter Trichotomy and Sharp Thresholds for the Price of Stability in Simple Symmetric Fractional Hedonic Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.1.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25627327](https://doi.org/10.5281/zenodo.25627327) · [All versions: 10.5281/zenodo.25555399](https://doi.org/10.5281/zenodo.25555399) · [Zenodo record](https://zenodo.org/records/25627327)

**Keywords:** fractional hedonic games, price of stability, neighborhood diversity, cograph, twin-cover, feedback vertex number, vertex integrity, treedepth, Nash stability, exact verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In simple symmetric fractional hedonic games on a graph G = (V, E) with |E| ≥ 1, Bilò et al. established PoS (G) < 2τ(G) in terms of the vertex cover number τ(G), and Hanaka, Ikeyama, and Ono (arXiv:2612.33066v2) proved PoS (G) ≤ min {n/4, τ(G)} (Theorem 3.1), constructed 2-trees with PoS (G) > (n − 4)/2592 (Theorem 3.2), and proved PoS(G)=(√(n)) on split graphs (Theorems 4.1–4.2), asking which structural graph parameters other than τ(G) bound PoS (G). Consolidating our v1.0.0 and v1.1.0 results with self-contained proofs, this version 1.1.1 establishes: 1. Bounded (O_(p)(1)): Besides τ(G), the fractional vertex cover number τ^(*)(G) satisfies PoS (G) ≤ τ^(*)(G) (proved explicitly via fractional weights and Lemma 2.9 of), and PoS (G) ≤ τ(G) ≤ 2ν(G). Every graph with neighborhood diversity nd (G) ≤ 3 satisfies PoS (G) ≤ 4 (with explicit deviation tables for P₃ cases 5 and 6, y ≥ 1, and OPT ≤ 2(n₁ + n₂)), and Δ(G) ≤ 2 satisfies PoS (G) = 1 (with optimality proof). 2. Sublinear unbounded (_p(√(n))): For every graph with |E| ≥ 1 and d = nd (G), we prove PoS(G)≤ d(⌊√(2n)⌋+1) (v1.1.1 retracts the unproved v1.1.0 claim (d+√(d^2+8d(n-1)))/2 to a conjecture). Matching (√(n)) families hold at nd = 8 (> k/17) and nd = 7 (H_(k)^(clique), > k/13). 3. Linear unbounded (Θ(n) at constant parameter): Adapting the Theorem 4.2 split-graph construction of by replacing W with m disjoint copies of K_(r) yields a cograph family G_(gen)(m, r) with explicit sets A, B, H achieving PoS > 9n/217 at r = 7 (proved globally optimal for all r ≥ 2) and PoS > (n + 2)/58 at r = 2 (td = 5, tc = 3, cvd = 3 for all m ≥ 1). A sharpened 2-tree with |X| = 6k + 8, |Y| = 3k + 4, |Z| = 27k + 44 (even k ≥ 4) achieves welfare cap < 10 and PoS > (n − 60)/740 (≈ 3.5× Theorem 3.2 of), with feedback vertex number fvs = 2 (both upper and lower bounds proved). Note that “sharp” in the title refers strictly to the proved regimes (nd ≤ 3 vs. 7, Δ ≤ 2, fvs = 2); the regimes nd ∈ {4, 5, 6}, fvs = 1, tc ∈ {1, 2}, fes ≥ 1, and subcubic graphs (Δ = 3) remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_fhg-structural-pos.pdf](Jung_2026_fhg-structural-pos.pdf) | 149,666 | `19aa32949c196b96a179842f917e1db1b9405d214b70fca5ec058b1059a83b7d` | [Zenodo](https://zenodo.org/records/25627327/files/Jung_2026_fhg-structural-pos.pdf?download=1) |
| fhg-structural-pos-reproduction-1.1.1.zip | 207,461 | `b214f30bf2fef1847e9fa27462bb497b7e7573a62e3b6f8250671b245526c79c` | [Zenodo](https://zenodo.org/records/25627327/files/fhg-structural-pos-reproduction-1.1.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `FhgPosBounds.lean`: `'HanakaFhgPosSharp.thm12_parameter_trichotomy_separation_ratios' does not depend on any axioms`
- `SharpThresholds.lean`: `'SharpThresholds.thm13_max_degree_2_stability' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `StructuralPoS.lean`: `'HanakaIkeyamaOnoFHGStructuralPoS.thm12_concrete_milestones' does not depend on any axioms`
- `verify_fhg_pos_bounds.c` (-O0, -O3): `ALL_6_SUITES_PASS`
- `verify_sharp_thresholds.c` (-O0, -O3): `VERDICT=PASS_ALL`
- `verify_structural_pos.c` (-O0, -O3): `VERDICT=PASS_ALL`
- `check_independent_pos_bounds.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `pos.py` (-ISB, -ISBO): `paths and cycles n<=9 checked; PoS>1 cases: []`
- `verify_fhg_pos_bounds.py` (-ISB, -ISBO): `ALL_6_SUITES_PASS`
- `verify_sharp_thresholds.py` (-ISB, -ISBO): `VERDICT=PASS_ALL`
- `verify_structural_pos.py` (-ISB, -ISBO): `VERDICT=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.1.1 | 2026-12-25 | [10.5281/zenodo.25627327](https://doi.org/10.5281/zenodo.25627327) |
| 1.1.0 | 2026-12-25 | [10.5281/zenodo.25617015](https://doi.org/10.5281/zenodo.25617015) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25555400](https://doi.org/10.5281/zenodo.25555400) |

## Cite

```bibtex
@misc{jung25555399,
  author = {Jung, Henry Chan},
  title = {Structural Parameter Trichotomy and Sharp Thresholds for the Price of Stability in Simple Symmetric Fractional Hedonic Games},
  year = {2026},
  version = {1.1.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25627327}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
