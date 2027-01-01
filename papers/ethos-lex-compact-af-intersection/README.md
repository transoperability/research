# Compact argumentation signatures on small frameworks and a four-extension obstruction to symmetry

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-23 · Preprint · 22 pages

[Version DOI: 10.5281/zenodo.25570386](https://doi.org/10.5281/zenodo.25570386) · [All versions: 10.5281/zenodo.24704641](https://doi.org/10.5281/zenodo.24704641) · [Zenodo record](https://zenodo.org/records/25570386) · [한국어](README_KO.md)

**Keywords:** abstract argumentation, compact signatures, stable semantics, implicit conflicts, maximal independent sets, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the compact signature questions of Baumann, Dvořák, Linsbichler, Spanring, Strass and Woltran, the stable, semi-stable, preferred and stage signature collections coincide through four arguments, with 1, 2, 4, 11 classes up to relabelling. At five arguments, a mask-coverage lemma () combines looplessness, zero diagonal bits, 0 ≤ m < 2²⁵, orbit minimality, the 9,608 unlabelled loopless digraph count and S₅-equivariance to show that the 9,608 supplied masks exhaust all 34 compact classes for each of the four semantics. On six arguments, crossing the symmetric threshold produces asymmetric compact signatures without leaving the common intersection: a seven-attack framework has four stable extensions covering the argument set and obstructing symmetric realization via an uncovered triple, separated from Baumann et al.’s three-extension, ten-attack obstruction by extension count, attack count and occurrence profile (). Proposition further proves that every framework on A₆ with stable family stb (F₂) lies between R₂ and R₂ ∪ {(3, 4), (3, 5)}, yielding exactly four realizations (all coinciding across all four semantics) with F₂ as the unique seven-attack minimum, while Proposition and Corollary give an exact combinatorial classification of the 49 realizations of stb (F₁) (minimum eight attacks, nine frameworks), prove that all 49 realizations coincide across all four semantics, and partition them into 11 isomorphism classes under Aut(ℰ₁) ≅ S₃ (compared with 3 isomorphism classes for stb (F₂)). Combining an isolated-argument and functional-digraph reduction () with the size-five census and an exhaustive check of 31,250 seven-attack frameworks on A₆, proves that every asymmetric stable-compact framework of any finite size n ≥ 0 has at least seven attacks, with equality if and only if it is isomorphic to F₂ plus n − 6 isolated arguments. Subset enumeration and independent pure-integer verifiers compare the signature collections, realizations and global minimality, and a C++ replay reproduces the size-six directed census log. A Lean 4 file also encodes the four-extension family, compactness and the symmetry obstruction, and the main-text proofs do not depend on it. At size six both intersection relations hold subject to independent non-C++ verification of the directed census. For seven or more arguments the semi-stable–stage equality remains open; a companion record reports a preferred–stage separation for every order from ten onward, leaving orders seven, eight and nine open here.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_ethos-lex-compact-af-intersection.pdf](Jung_2026_ethos-lex-compact-af-intersection.pdf) | 199,440 | `eb57503a5592c78ffdd96541f3c0716f7448b9c3a5da333f14fb813287c93841` | [Zenodo](https://zenodo.org/records/25570386/files/Jung_2026_ethos-lex-compact-af-intersection.pdf?download=1) |
| ethos-lex-compact-af-intersection-reproduction-1.0.8.zip | 264,365 | `3f3feaccc861e4e0a14d914a5aa0ed9f06eb744f2e1a5cea6c994149c9480ba3` | [Zenodo](https://zenodo.org/records/25570386/files/ethos-lex-compact-af-intersection-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CompactAFIntersection.lean`: `'CompactAFIntersection.f2_impossible_for_any_symmetric_graph' depends on axioms: [propext, Quot.sound]`
- `ethos_af_n6.cpp` (-O0, -O3): `N6_SUMMARY comp_af=(36379,36379,36379,68675) sig_iso=(stb=158,sem=158,prf=158,stg=158) extra_vs_stb=(prf=0,sem=0,stg=0) `
- `verify_ethos_compact_af_v1.py` (-ISB, -ISBO): `ETHOS_COMPACT_AF_VERIFIED n1_n4_labeled_equal=1 n5_canon=9608 n5_iso=34 n6_undir=156 n6_extra_asym=2 n6_log_match=1 neg_`
- `verify_ethos_e1_orbits_v1.py` (-ISB, -ISBO): `ETHOS_E1_ORBITS_VERIFIED e1_four_sem_eq=49/49 e1_iso_classes=8:2,9:5,10:3,11:1 e1_iso_total=11 e2_iso_total=3 neg_contro`
- `verify_ethos_f2_rigidity_v1.py` (-ISB, -ISBO): `ETHOS_F2_RIGIDITY_VERIFIED e2_realizations=4 e2_min_attacks=7 e2_min_count=1 e2_all_four_sem_eq=4 e1_realizations=49 e1_`
- `verify_ethos_global_min_v1.py` (-ISB, -ISBO): `ETHOS_GLOBAL_MIN_VERIFIED func6_compact=9945 func6_asym=0 n6_7atk_asym_indeg0_2=60 n6_7atk_classes=1 e1_total=49 e1_size`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-23 | [10.5281/zenodo.25570386](https://doi.org/10.5281/zenodo.25570386) |
| 1.0.7 | 2026-12-23 | [10.5281/zenodo.25568217](https://doi.org/10.5281/zenodo.25568217) |
| 1.0.6 | 2026-12-23 | [10.5281/zenodo.25552098](https://doi.org/10.5281/zenodo.25552098) |
| 1.0.5 | 2026-12-23 | [10.5281/zenodo.25548891](https://doi.org/10.5281/zenodo.25548891) |
| 1.0.4 | 2026-12-17 | [10.5281/zenodo.25312483](https://doi.org/10.5281/zenodo.25312483) |
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25266253](https://doi.org/10.5281/zenodo.25266253) |

## Cite

```bibtex
@misc{jung24704641,
  author = {Jung, Henry Chan},
  title = {Compact argumentation signatures on small frameworks and a four-extension obstruction to symmetry},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25570386}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
