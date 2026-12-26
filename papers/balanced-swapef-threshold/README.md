# Balanced Swap-Envy-Free Allocations at the Threshold q = 2t + 1: Small Numbers of Agents and Explicit Failure Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-23 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25555350](https://doi.org/10.5281/zenodo.25555350) · [All versions: 10.5281/zenodo.25555349](https://doi.org/10.5281/zenodo.25555349) · [Zenodo record](https://zenodo.org/records/25555350)

**Keywords:** fair division, balanced allocation, swap envy-freeness, Johnson graph, Lopsided Lovasz Local Lemma, probabilistic method, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Cookson, de Raaij, Dupré la Tour, and Shah (arXiv:2612.29275v1) established a sharp asymptotic dichotomy for balanced t-swap-envy-free (t-swapEF) allocations of indivisible items into equal bundles of size q under arbitrary valuations (Definition 11 and Theorem 4): existence holds for every number of agents n when q ≤ 2t, whereas non-existence occurs for every sufficiently large n under a common monotone submodular valuation when q ≥ 2t + 1. Their Theorem 4(ii) states non-existence for all sufficiently large n without an explicit threshold. We chart the finite-n frontier at the threshold q = 2t + 1. (i) For n = 2 and every q ≥ 1 under arbitrary heterogeneous valuations, at least two ordered balanced 1-swapEF allocations exist. (ii) By proving that every closed t-ball in the Johnson graph J(4t + 2, 2t + 1) has exact size half the vertex set and that distinct centers determine distinct balls, we show that a balanced t-swapEF allocation exists for arbitrary heterogeneous valuations whenever n(n − 1) ≤ C(4t + 2, 2t + 1) (with equality closed for every n ≥ 4 via a disjoint-pair overlap lemma); at t = 1, q = 3 this establishes existence for all n ≤ 5, while an exact branch-and-bound certification on J(8, 4) yields existence for n ≤ 4 at t = 1, q = 4. (iii) Applying the Erdős–Spencer Lopsided Lovász Local Lemma raises the guaranteed existence threshold at q = 2t + 1 quadratically from Θ(2^(2t)/t^(1/4)) to (4^2t/√(t)). (iv) Pairing complementary swapped bundles in the random-valuation construction yields pure-integer certified non-existence at t = 1, q = 3 for every n ≥ 22,529 by an elementary factorial bound and for every n ≥ 19,729 via Robbins’ Stirling inequality. The exact smallest failing number of agents at t = 1, q = 3 remains open in [6, 19,729].

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_balanced-swapef-threshold.pdf](Jung_2026_balanced-swapef-threshold.pdf) | 151,388 | `815cb8adf0c857f3dcca1a618378341a72cbc25e96be93efd6cf80892d563792` | [Zenodo](https://zenodo.org/records/25555350/files/Jung_2026_balanced-swapef-threshold.pdf?download=1) |
| balanced-swapef-threshold-reproduction-1.0.0.zip | 173,811 | `711ec91f482cb43bcf38687b00f3cc20f615e20b89db61f12ad6347027973719` | [Zenodo](https://zenodo.org/records/25555350/files/balanced-swapef-threshold-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BalancedSwapEF.lean`: `'BalancedSwapEF.thm4_universal_monotonicity' depends on axioms: [propext, Quot.sound]`
- `verify_balanced_swapef.c` (-O0, -O3): `NEG_CONTROLS: 4/4 CAUGHT`
- `verify_balanced_swapef.py` (-ISB, -ISBO): `BALANCED_SWAPEF_VERIFIER_PASS j63=19/20 n5=1680/420420 j84=35/0/41 lll=3,24,317,4473,64879 ub=22529/19729 neg=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25555350](https://doi.org/10.5281/zenodo.25555350) |

## Cite

```bibtex
@misc{jung25555349,
  author = {Jung, Henry Chan},
  title = {Balanced Swap-Envy-Free Allocations at the Threshold q = 2t + 1: Small Numbers of Agents and Explicit Failure Bounds},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25555350}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
