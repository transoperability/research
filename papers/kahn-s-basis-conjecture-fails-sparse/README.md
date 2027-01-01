# Kahn's Basis Conjecture Fails for Sparse Paving Matroids (P8'' and P8), with a Divisibility Law for Harvey's Wheel Arrays

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25618370](https://doi.org/10.5281/zenodo.25618370) · [All versions: 10.5281/zenodo.25618369](https://doi.org/10.5281/zenodo.25618369) · [Zenodo record](https://zenodo.org/records/25618370)

**Keywords:** matroid theory, Kahn's conjecture, Rota's basis conjecture, sparse paving matroids, P8, wheel graph, combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Harvey (arXiv:2612.37886v1) recently disproved Kahn’s 1991 conjecture on matroid bases for every even rank n = 2m ≥ 4 using graphic wheel matroids M(W_(n)) and a four-basis block array. We show that the same n = 4 array also fails for the sparse paving matroids P₈^(″) and the ternary matroid P₈ (Oxley, Matroid Theory, 2011, p. 651), contrasting with Geelen and Humphries’s proof of Rota’s basis conjecture for paving matroids. Moreover, P₈^(″) is relaxation-minimal on this array: relaxing any single one of its 8 circuit-hyperplanes yields a solvable instance. For Harvey’s generalized wheel arrays H_(2m)(r, c), we prove the necessary divisibility condition m ∣ rc for all m ≥ 2, establish sufficiency when c = m via a closed-form selection (checked for m = 2, …, 10), verify exact “if and only if” for m = 2 (exhaustive) and m = 3 (SAT/DRAT), and record partial certificates for m = 4. Finally, we verify exhaustively that Kahn’s conjecture holds for all rank-3 matroids whenever only two distinct bases appear in the array (crediting rank ≤ 2 to Dinitz/Galvin). We transparently separate hand proofs, finite exact enumerations, and Lean 4 scope.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| kahn-s-basis-conjecture-fails-sparse-reproduction-1.0.0.zip | 150,394 | `cbb5c1afecdd089d19d0de5ecd5753e63e61cceabcbb6d51061e835e259637ae` | [Zenodo](https://zenodo.org/records/25618370/files/kahn-s-basis-conjecture-fails-sparse-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_kahn-s-basis-conjecture-fails-sparse.pdf](Jung_2026_kahn-s-basis-conjecture-fails-sparse.pdf) | 97,208 | `d278875a92c7db7bce43cfc5498d2ff7e4fa38c31c7f9dcf8bfcc1f975020b8f` | [Zenodo](https://zenodo.org/records/25618370/files/Jung_2026_kahn-s-basis-conjecture-fails-sparse.pdf?download=1) |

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
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618370](https://doi.org/10.5281/zenodo.25618370) |

## Cite

```bibtex
@misc{jung25618369,
  author = {Jung, Henry Chan},
  title = {Kahn's Basis Conjecture Fails for Sparse Paving Matroids (P8'' and P8), with a Divisibility Law for Harvey's Wheel Arrays},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618370}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
