# Better Constants for Sparse Correlated and Coarse Correlated Equilibria

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25697794](https://doi.org/10.5281/zenodo.25697794) · [All versions: 10.5281/zenodo.25615878](https://doi.org/10.5281/zenodo.25615878) · [Zenodo record](https://zenodo.org/records/25697794)

**Keywords:** sparse correlated equilibrium, coarse correlated equilibrium, Ramsey theory, tower sparsity, bimatrix games, exact arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We tighten the constant factors in the sparse equilibrium constructions of Chen, Daskalakis, Farina, Golowich, and Platanos (On the Computation of Sparse Equilibria in Normal-Form Games, arXiv:2612.12219v1, 7 December 2026). First, for two-player correlated equilibrium (CE) support growth, we replace the triangular/square averaging argument in Proposition 4.6 of Chen et al. by the truncated-square index set P(r, m) = {(ℓ, j): 0 ≤ ℓ, j < m, ℓ + j ≤ r} and define B^(*)(r) = min_(m)2m/|P(r, m)|. Whenever B^(*)(r) < δ, any sequence of rounds satisfying the summed-gain hypothesis (16) of Chen et al. with parameter δ has length strictly below twr (r + k) for a log^(*)-size term k. In particular, r=⌊(2+√(2))/δ⌋+1 suffices, and B^(*)(r) is the exact optimum of the averaging step at fixed r (though not of the tower height itself). Combining this with improved linear-program accuracy (: primal and dual LPs solved to accuracy ε/20 each, so non-returning rounds satisfy the hypothesis with δ = 0.9ε) lowers the illustrative round-tower height at ε = 1/10 from 961 to 41 (or 141 at the original δ = ε/4); heights minimize r + k over integers r ≥ 2, 2 ≤ m ≤ r + 1 with 2m/|P(r, m)| < δ. Crucially, the CE sparsity bound remains a tower of height Θ(1/ε); the open question of Section 5 (p. 27), the exp (poly(1/ε)) target of Section 4.3, and the doubt recorded in footnote 4 (p. 26) of Chen et al. remain open. Second, for normal-form coarse correlated equilibria (NFCCE) in bimatrix games, using T = ⌊1/ε⌋ + 1 rounds and mixing reciprocal weights c = 1/i and c^(′) = 1/(i + 1) yields 2(⌊1/ε⌋ + 1)-sparse ε-NFCCE with player 1’s ex-post gap at most ε, improving on the bimatrix bound of Theorem 5 (2⌈4/ε⌉) of Chen et al.; Theorem 6 (2⌈8/ε⌉) concerns general games under oracle access and is not directly comparable. Exact arithmetic checks cover all rational identities, LP duality certificates for r ≤ 12, tower-height tables, and 144 exact-saddle game instances; Lean 4 formalizes the underlying integer and rational arithmetic only.

Open question. Main open question (still open). As asked in Section 5 (p. 27) of [cited in the paper], can the tower sparsity of approximate correlated equilibria in two-player normal-form games be improved below a tower of height Θ(1/ε)—in particular, to the exp (poly(1/ε)) target discussed in Section 4.3 and footnote 4 (p. 26)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sparse-equilibria-better-constants.pdf |  | `d4dded97943b2b668c6a8b9ada5d4bded8b9e0c42c356ef45ac9b8ca5822d1c1` | [Zenodo](https://zenodo.org/records/25697794/files/Jung_2026_sparse-equilibria-better-constants.pdf?download=1) |
| sparse-equilibria-better-constants-reproduction-1.0.4.zip |  | `a442680d7a7ba169c52ae0110c12be6ff73280bf6185df450f9849e753ee47ea` | [Zenodo](https://zenodo.org/records/25697794/files/sparse-equilibria-better-constants-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SparseEqLemmas.lean`: `'SparseEqLemmas.thm16_mixture_numerals' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_sparseeq.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_sparseeq.py` (-ISB, -ISBO): `checks 8 passed 8`
- `verify_sparseeq.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25697794](https://doi.org/10.5281/zenodo.25697794) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25676333](https://doi.org/10.5281/zenodo.25676333) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25670704](https://doi.org/10.5281/zenodo.25670704) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25627569](https://doi.org/10.5281/zenodo.25627569) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615879](https://doi.org/10.5281/zenodo.25615879) |

## Cite

```bibtex
@misc{jung25615878,
  author = {Jung, Henry Chan},
  title = {Better Constants for Sparse Correlated and Coarse Correlated Equilibria},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25697794}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
