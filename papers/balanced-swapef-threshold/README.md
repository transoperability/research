# Balanced Swap-Envy-Free Allocations at the Threshold q = 2t + 1

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25795209](https://doi.org/10.5281/zenodo.25795209) · [All versions: 10.5281/zenodo.25555349](https://doi.org/10.5281/zenodo.25555349) · [Zenodo record](https://zenodo.org/records/25795209)

**Keywords:** fair division, balanced allocation, swap envy-freeness, Johnson graph, Lopsided Lovasz Local Lemma, probabilistic method, B2AGI, Transoperability, Theory of Transoperability, ToT, Lopsided Lov\'asz Local Lemma

## Abstract

Cookson, de Raaij, Dupré la Tour, and Shah (arXiv:2612.29275v1) established a sharp asymptotic dichotomy for balanced t-swap-envy-free (t-swapEF) allocations of indivisible items into equal bundles of size q under arbitrary valuations (Definition 11 and Theorem 4): existence holds for every number of agents n when q ≤ 2t, whereas non-existence occurs for every sufficiently large n under a common monotone submodular valuation when q ≥ 2t + 1. Their Theorem 4(ii) states non-existence for all sufficiently large n without an explicit threshold. We chart the finite-n frontier at the threshold q = 2t + 1. (i) For n = 2 and every q ≥ 1 under arbitrary heterogeneous valuations, at least two ordered balanced 1-swapEF allocations exist. (ii) By proving that every closed t-ball in the Johnson graph J(4t + 2, 2t + 1) has exact size half the vertex set and that distinct centers determine distinct balls, we show that a balanced t-swapEF allocation exists for arbitrary heterogeneous valuations whenever n(n − 1) ≤ C(4t + 2, 2t + 1) (with equality closed for every n ≥ 4 via a disjoint-pair overlap lemma); at t = 1, q = 3 this establishes existence for all n ≤ 5, while an exact branch-and-bound certification on J(8, 4) yields existence for n ≤ 4 at t = 1, q = 4. (iii) Applying the Erdős–Spencer Lopsided Lovász Local Lemma raises the guaranteed existence threshold at q = 2t + 1 quadratically from Ω(2^(2t)/t^(1/4)) to (4^2t/√(t)) with leading constant 1/(4e), and the cluster-expansion local lemma improves this directly to 8n − 16 ≤ V_(t) = C(4t + 2, 2t + 1) (leading constant 1/8); whether this Ω(V_(t)) scale is the true order of the threshold is open. (iv) Pairing complementary swapped bundles in the random-valuation construction yields pure-integer certified non-existence at t = 1, q = 3 for every n ≥ 22,529 by an elementary factorial bound and for every n ≥ 19,729 via Robbins’ Stirling inequality. The exact smallest failing number of agents at t = 1, q = 3 remains open in [6, 19,729].

Open question. Exact smallest failing number of agents n^(*)(1, 3) ∈ [6, 19,729]. Does an explicit valuation on 18 items (n = 6, q = 3) admit no balanced 1-swapEF allocation, or can the full Shearer region of the doubled line graph G push universal existence at q = 3 past n = 5 (and the asymptotic constant above 1/8)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_balanced-swapef-threshold.pdf |  | `755aed9ee814fae555656a90299c18f4797b7df77c260690cbed3925db6ed773` | [Zenodo](https://zenodo.org/records/25795209/files/Jung_2026_balanced-swapef-threshold.pdf?download=1) |
| balanced-swapef-threshold-reproduction-1.0.2.zip |  | `d01df83100dcb32d29e8cc32b23d161571536d6bfe8fac2ed4ef0268c4ff258f` | [Zenodo](https://zenodo.org/records/25795209/files/balanced-swapef-threshold-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BalancedSwapEF.lean`: `'BalancedSwapEF.thm4_universal_monotonicity' depends on axioms: [propext, Quot.sound]`
- `verify_balanced_swapef.c` (-O0, -O3): `NEG_CONTROLS: 4/4 CAUGHT`
- `verify_balanced_swapef.py` (-ISB, -ISBO): `BALANCED_SWAPEF_VERIFIER_PASS j63=19/20 n5=1680/420420 j84=35/0/41 lll=3,24,317,4473,64880 ce=4,33,431,6079,88181 ub=225`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25795209](https://doi.org/10.5281/zenodo.25795209) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651209](https://doi.org/10.5281/zenodo.25651209) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25555350](https://doi.org/10.5281/zenodo.25555350) |

## Cite

```bibtex
@misc{jung25555349,
  author = {Jung, Henry Chan},
  title = {Balanced Swap-Envy-Free Allocations at the Threshold q = 2t + 1},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25795209}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
