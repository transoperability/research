# Core Absorption for Iterated Pathwidth and Degeneracy Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25684443](https://doi.org/10.5281/zenodo.25684443) · [All versions: 10.5281/zenodo.25672130](https://doi.org/10.5281/zenodo.25672130) · [Zenodo record](https://zenodo.org/records/25684443)

**Keywords:** iterated treewidth, iterated pathwidth, core absorption, chromatic number, maximum degree, degeneracy, chordal completion, interval graph, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Illingworth, Karol, Liu, Micek, Mohar, Norin, Steiner, and Wood (Iterated Treewidth, arXiv:2612.04784v1, December 2026) introduced the starred iterated treewidth itw^(*)(G) and iterated pathwidth ipw^(*)(G), proving itw^(*)(G) ≤ χ(G) (Theorem 3.1) and ipw^*(G) ≤ ⌊ (3)/(2)(G) ⌋ (Corollary 3.3), and asking whether the constant (3)/(2) can be improved. We classify all 64 labelled 4-vertex cores S inside graphs H = I ∪ S with an independent set I of arbitrary size: every non-C₄ class (10 isomorphism classes, 61 labelled graphs) satisfies ipw^(*)(I ∪ S) ≤ 2, while C₄ is the sole exception (ipw^(*)(I ∪ C₄) ≤ 3, tight for K_(2, 2, 2)). Following the proof of Lemma 2.6 of the paper, this also yields ipw^(*)(I ∪ S) ≤ 3 across all 1024 labelled 5-vertex cores (g(5) = 3). Consequently, ipw^(*)(G) ≤ 3, 5, 6, 8 for χ(G) = 3, 4, 5, 6 (improving 4, 6, 7, 9, with χ = 3 tight for K_(2, 2, 2)), and via Brooks’ Theorem ipw^(*)(G) ≤ 5, 6, 8 for Δ(G) = 4, 5, 6 (improving 6, 7, 9). The case Δ = 3 (ipw^(*) ≤ 3) follows from Adiga–Chandran combined with Lemma 3.6, and the case χ = 2 (ipw^(*) ≤ 2) is the bag argument used for G_(n) after Lemma 3.6 of the paper, applied to an arbitrary bipartite graph. A 10-vertex boundary graph U₁₀ (χ = 4, degeneracy 3, with U₁₀ − {0, 1} bipartite) has itw^(*)(U₁₀) = 2 and ipw^(*)(U₁₀) = 3. For degeneracy, a short variant of Theorem 3.1 gives the observation itw^(*)(G) ≤ d for every d-degenerate graph (d ≥ 1). This is tight for d = 1, 2, 3: at d = 3 the minimum order is 8, witnessed by H₈^(*) (one of exactly four such 8-vertex graphs, isomorphic to graph6 GCrfrw), and joining H₈^(*) with m copies of K_2 yields an (8 + 2m)-vertex graph L_(m) of degeneracy d = 2m + 3 with itw^(*)(L_(m)) = (d + 3)/2, exceeding by 1 the value (d + 1)/2 of K_(2, …, 2, 1) (with m + 2 parts of size 2 and one part of size 1) for every odd d ≥ 3. All 1024 one-vertex extensions of the four 8-vertex witnesses still have itw^(*) = 3.

Open question. (1) Can the constant (3)/(2) in Corollary 3.3 of [cited in the paper] be improved for all χ? (First concrete case: is there a 4-colourable graph with ipw^(*) = 5?) (2) Does some 4-degenerate graph satisfy itw^(*) = 4? (3) Is itw^(*) ≤ d tight for every odd d ≥ 5? Start here. The 9-vertex witness-extension step is closed: adding one vertex with an arbitrary neighbourhood to any of the four 8-vertex witnesses (4 × 256 = 1024 graphs, exact computation in checks/verify_extensions.c) always yields itw^(*) = 3, …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| iterated-treewidth-core-absorption-reproduction-1.0.2.zip |  | `636a9ae6f8ef2fa1d4f54eaf63ac49ec1ed54d2050e61be7f4b2fb8d3c5c4e6b` | [Zenodo](https://zenodo.org/records/25684443/files/iterated-treewidth-core-absorption-reproduction-1.0.2.zip?download=1) |
| Jung_2026_iterated-treewidth-core-absorption.pdf |  | `f5270b34924708f7d5940cfb17ca221826e3b29c400bd35cf5080acf88fbc21c` | [Zenodo](https://zenodo.org/records/25684443/files/Jung_2026_iterated-treewidth-core-absorption.pdf?download=1) |

## Machine check before release

- `verify_extensions.c` (-O0, -O3): `TOTAL: ext=1024 itw3=1024 d4=532`
- `verify_iterated_treewidth.c` (-O0, -O3): `FNV1A_64=7078178c8362836a`
- `verify_iterated_treewidth.lean`: `'IteratedTreewidthChecks.thm12_odd_degeneracy_join_lift' depends on axioms: [propext, Quot.sound]`
- `census.py` (-ISB, -ISBO): `  flags: [('deg3 itw3', 'GCrfrw'), ('deg3 itw3', 'GCzbrw'), ('deg3 itw3', 'GCx~bs'), ('deg3 itw3', 'GEnffS')] total 4`
- `cores.py` (-ISB, -ISBO): `5-vertex cores, 30 random samples: max ipw* = 3`
- `h8_iso.py` (-ISB, -ISBO): `GEnffS n=8 m=17 degen=3 itw*=3 ipw*=3 isomorphic_to_H8*=False`
- `itw_check.py` (-ISB, -ISBO): `H8*+K2bar n=10 m=32 degen=5 itw*=4 ipw*=4`
- `u10.py` (-ISB, -ISBO): `omega(H8*) = 3`
- `verify_iterated_treewidth.py` (-ISB, -ISBO): `FNV1A_64=7078178c8362836a`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25684443](https://doi.org/10.5281/zenodo.25684443) |
| 1.0.0 | 2026-12-27 | [10.5281/zenodo.25672131](https://doi.org/10.5281/zenodo.25672131) |

## Cite

```bibtex
@misc{jung25672130,
  author = {Jung, Henry Chan},
  title = {Core Absorption for Iterated Pathwidth and Degeneracy Bounds},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25684443}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
