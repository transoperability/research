# Price of Stability Thresholds in Simple Symmetric Fractional Hedonic Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.1.12 · 2026-12-30 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25766504](https://doi.org/10.5281/zenodo.25766504) · [All versions: 10.5281/zenodo.25555399](https://doi.org/10.5281/zenodo.25555399) · [Zenodo record](https://zenodo.org/records/25766504)

**Keywords:** fractional hedonic games, price of stability, neighborhood diversity, cograph, twin-cover, feedback vertex number, vertex integrity, treedepth, Nash stability, exact verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In simple symmetric fractional hedonic games on a graph G = (V, E) with |E| ≥ 1, Bilò et al. established PoS (G) < 2τ(G) in terms of the vertex cover number τ(G), and Hanaka, Ikeyama, and Ono (arXiv:2612.33066v2) proved PoS (G) ≤ min {n/4, τ(G)} for n ≥ 4 (Theorem 3.1), constructed 2-trees with PoS (G) > (n − 4)/2592 (Theorem 3.2), and proved PoS(G)=(√(n)) on split graphs (Theorems 4.1–4.2), asking which structural graph parameters other than τ(G) bound PoS (G). This version establishes: 1. Bounded (O_(p)(1)): Besides τ(G), the fractional vertex cover number τ^(*)(G) satisfies PoS (G) ≤ τ^(*)(G) (proved explicitly via fractional weights and Lemma 2.9 of), and PoS (G) ≤ τ(G) ≤ 2ν(G). Every graph with nd (G) ≤ 2 satisfies PoS (G) ≤ 2. For nd (G) = 3 and n₃ > n₁ + n₂, Case 5 and Case 6 with an integer x in its stability interval (or n₁ = 1) satisfy PoS (G) ≤ 4, and the family P₃: C − I − I with class sizes (N, r, Nr − 1), r ≥ 2, N ≥ 10r, satisfies PoS (G) ≤ 31/10 (sharp for the welfare bound used). Moreover every graph with nd (G) ≤ 3 satisfies PoS (G) < 16/3. Also Δ(G) ≤ 2 satisfies PoS (G) = 1 (with deficit optimality proof). 2. Sublinear unbounded (O(√(dn)) upper bound; (√(n)) at nd = 7): For every graph with |E| ≥ 1 and d = nd (G), we prove PoS(G)≤ (d+√(d^2+8d(n-1)))/2 (). The nd = 7 family H_(k)^(clique) satisfies PoS > 2k/17 unconditionally; the nd = 8 family (> 2k/21) is conditional on the full forcing argument retained from v1.0.0. 3. Linear unbounded (Θ(n) at constant parameter): Adapting the Theorem 4.2 split-graph construction of by replacing W with m disjoint copies of K_(r) yields a cograph family G_(gen)(m, r) with explicit sets A, B, H achieving PoS > 9n/217 at r = 7 (proved globally optimal for all r ≥ 2) and PoS > (n + 2)/58 at r = 2 (td = 5, tc = 3, cvd = 3 for all m ≥ 1). A sharpened 2-tree with |X| = 6k + 8, |Y| = 3k + 4, |Z| = 27k + 44 (even k ≥ 4) achieves welfare cap < 10 and PoS > (n − 60)/740 (≈ 3.5× Theorem 3.2 of), with feedback vertex number fvs = 2 (both upper and lower bounds proved), and a pendant-anchored family H_(k)^(′) (fvs ≤ 3) achieves PoS > k/19 unconditionally. Note that these bounds refer strictly to the proved regimes; boundedness of PoS for fvs = 1, bounded fes ≥ 1, and subcubic graphs (Δ = 3) remains open. For tc ≤ 1 one has PoS ≤ 2 (Proposition, an independent proof), while for tc = cvd = fvs = 2 (and td ≤ 4) an explicit cograph family achieves PoS > (n + 2)/42 (Proposition). Concurrently, Eriksson announced the sharp bound PoS < 2 with supremum 2 at tc = cvd = 1 and unbounded PoS at tc = cvd = 2.

Open question. (1) What is the smallest d ∈ {4, 5, 6, 7} for which PoS is unbounded on graphs with nd (G) = d, and what is the supremum of PoS over graphs with nd (G) = 3? (2) Is PoS (G) bounded for fvs (G) = 1, bounded fes (G) ≥ 1, or subcubic graphs (Δ(G) = 3)? (3) How far below 9 + 1/(4k) can the H_(k)^(′) welfare cap be lowered? Start here. Test graphs with nd (G) = 4 whose quotient is a path: search over class sizes for instances in which every Nash-stable partition has small welfare.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_fhg-structural-pos.pdf |  | `508de87af24a5193a724537eb4d54585640a190d01f66f767ece89b3c7b5069d` | [Zenodo](https://zenodo.org/records/25766504/files/Jung_2026_fhg-structural-pos.pdf?download=1) |
| fhg-structural-pos-reproduction-1.1.12.zip |  | `05167e2c7b2e62f4997caf053912b5f6fbd413863b50aa99c8fa6df11e3d29a6` | [Zenodo](https://zenodo.org/records/25766504/files/fhg-structural-pos-reproduction-1.1.12.zip?download=1) |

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
- `verify_nd3_all.py` (-ISB, -ISBO): `VERDICT=PASS_ALL`
- `verify_sharp_thresholds.py` (-ISB, -ISBO): `VERDICT=PASS_ALL`
- `verify_structural_pos.py` (-ISB, -ISBO): `VERDICT=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.1.12 | 2026-12-30 | [10.5281/zenodo.25766504](https://doi.org/10.5281/zenodo.25766504) |
| 1.1.11 | 2026-12-29 | [10.5281/zenodo.25754501](https://doi.org/10.5281/zenodo.25754501) |
| 1.1.10 | 2026-12-29 | [10.5281/zenodo.25743524](https://doi.org/10.5281/zenodo.25743524) |
| 1.1.9 | 2026-12-29 | [10.5281/zenodo.25737270](https://doi.org/10.5281/zenodo.25737270) |
| 1.1.8 | 2026-12-29 | [10.5281/zenodo.25729730](https://doi.org/10.5281/zenodo.25729730) |
| 1.1.7 | 2026-12-29 | [10.5281/zenodo.25722815](https://doi.org/10.5281/zenodo.25722815) |
| 1.1.6 | 2026-12-28 | [10.5281/zenodo.25701257](https://doi.org/10.5281/zenodo.25701257) |
| 1.1.5 | 2026-12-28 | [10.5281/zenodo.25697250](https://doi.org/10.5281/zenodo.25697250) |
| 1.1.4 | 2026-12-27 | [10.5281/zenodo.25676288](https://doi.org/10.5281/zenodo.25676288) |
| 1.1.2 | 2026-12-27 | [10.5281/zenodo.25669811](https://doi.org/10.5281/zenodo.25669811) |
| 1.1.1 | 2026-12-25 | [10.5281/zenodo.25627327](https://doi.org/10.5281/zenodo.25627327) |
| 1.1.0 | 2026-12-25 | [10.5281/zenodo.25617015](https://doi.org/10.5281/zenodo.25617015) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25555400](https://doi.org/10.5281/zenodo.25555400) |

## Cite

```bibtex
@misc{jung25555399,
  author = {Jung, Henry Chan},
  title = {Price of Stability Thresholds in Simple Symmetric Fractional Hedonic Games},
  year = {2026},
  version = {1.1.12},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25766504}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
