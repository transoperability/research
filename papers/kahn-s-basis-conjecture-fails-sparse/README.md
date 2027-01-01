# Sparse Paving Counterexamples to Kahn's Conjecture and Harvey's Wheel Arrays

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25680024](https://doi.org/10.5281/zenodo.25680024) · [All versions: 10.5281/zenodo.25618369](https://doi.org/10.5281/zenodo.25618369) · [Zenodo record](https://zenodo.org/records/25680024)

**Keywords:** matroid theory, Kahn's conjecture, Rota's basis conjecture, sparse paving matroids, P8, wheel graph, combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Kahn’s 1991 conjecture on matroid bases was disproved for n = 4 via the wheel matroid M(W₄) by Ho Boon Suan (2 August 2026), and for every even rank n = 2m ≥ 4 (stating the odd case n ≥ 5 without proof) by Harvey (arXiv:2612.37886v1) using graphic wheel matroids M(W_(n)) and a four-basis block array. We show that Harvey’s n = 4 array H₄(1, 1) also fails for the sparse paving matroids P₈^(″) and the ternary matroid P₈ (Oxley, Matroid Theory, 2011, p. 651), contrasting with Geelen and Humphries’s proof of Rota’s basis conjecture for paving matroids. Moreover, P₈^(″) is relaxation-minimal on H₄(1, 1): relaxing any single one of its 8 circuit-hyperplanes yields a solvable instance. Across all nine grids H₄(r, c) (r, c ∈ {1, 2, 3}), all three matroids M(W₄), P₈^(″), and P₈ admit a Kahn selection if and only if 2 ∣ rc. For Harvey’s generalized wheel arrays H_(2m)(r, c), we prove the necessary divisibility condition m ∣ rc for all m ≥ 2, prove sufficiency when c = m via an explicit closed-form selection (verified for m = 2, …, 10), close m ∈ {2, 3} from necessity together with the c = m and r = m constructions (with m = 2 also checked exhaustively over all 9 grids), and settle m = 4 completely (4 ∣ rc) via certificates and row-reversal symmetry. Finally, we verify exhaustively that Kahn’s conjecture holds for all rank-3 matroids whenever only two distinct bases appear in the array (noting that rank ≤ 2 is elementary: for rank 2 the array is 2 × 2 and follows from the 2-choosability of the 4-cycle). We transparently separate hand proofs, finite exact enumerations, and Lean 4 scope.

Open question. Does Kahn’s conjecture hold for all rank-3 matroids (allowing three or more distinct bases), or does a rank-3 counterexample exist?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| kahn-s-basis-conjecture-fails-sparse-reproduction-1.0.4.zip |  | `648ed7da5e96af67390690c6a4e07fb4900eaf5c8b6780f3b5a788bd946a45bb` | [Zenodo](https://zenodo.org/records/25680024/files/kahn-s-basis-conjecture-fails-sparse-reproduction-1.0.4.zip?download=1) |
| Jung_2026_kahn-s-basis-conjecture-fails-sparse.pdf |  | `87b7885abca4fb3dbed980f5d63cdb55c68d213ce0953d41d06cfd4903ea2869` | [Zenodo](https://zenodo.org/records/25680024/files/Jung_2026_kahn-s-basis-conjecture-fails-sparse.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `KahnPackage.lean`: `'HarveyKahn.thm16_catalan_johnson_strict_deficit_ge3' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_kahn_package_c99.c` (-O0, -O3): `SUMMARY CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=acebdbad66884076`
- `check_independent_kahn.py` (-ISB, -ISBO): `SUMMARY 30/30 PASS_ALL`
- `verify_kahn_package.py` (-ISB, -ISBO): `SUMMARY CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=acebdbad66884076`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25680024](https://doi.org/10.5281/zenodo.25680024) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25674017](https://doi.org/10.5281/zenodo.25674017) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25665112](https://doi.org/10.5281/zenodo.25665112) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618370](https://doi.org/10.5281/zenodo.25618370) |

## Cite

```bibtex
@misc{jung25618369,
  author = {Jung, Henry Chan},
  title = {Sparse Paving Counterexamples to Kahn's Conjecture and Harvey's Wheel Arrays},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25680024}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
