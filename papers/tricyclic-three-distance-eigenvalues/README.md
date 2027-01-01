# Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25803209](https://doi.org/10.5281/zenodo.25803209) · [All versions: 10.5281/zenodo.25622520](https://doi.org/10.5281/zenodo.25622520) · [Zenodo record](https://zenodo.org/records/25803209)

**Keywords:** distance matrix, distance eigenvalues, tricyclic graphs, complete bipartite graphs, spectral graph theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve Problem 5.1 of Hayat and Khan (arXiv:2612.32925v1, Section 5, p. 14) by proving that the unique connected tricyclic graph with exactly three distinct distance eigenvalues is the complete bipartite graph K_(2, 4), whose distance spectrum is 4 + 2√(3), 4 - 2√(3), [-2]^4. The proof rests on a general structural obstruction for connected graphs with three distinct distance eigenvalues: using the rank-one identity D² − sD + pI = αα^(⊤) of Koolen, Hayat, and Iqbal, we prove that every path P = x₀x₁…x_(L) whose internal vertices have degree 2 satisfies L ≤ 4 or L + d_(out)(x₀, x_(L)) ≤ 9, where d_(out) is the x₀–x_(L) distance avoiding the interior of P, and give a one-line exact proof that the threshold 10 is sharp for this argument (Δ₁^(⊤)DΔ₄ = −1 whenever L ≥ 5 and L + d_(out) = 9). Combined with the leaf and attached-cycle lemmas of Hayat and Khan (Corollary 3.3, Lemma 3.4, and Lemma 3.6), this path-length bound implies that every connected c-cyclic graph (c ≥ 2) with three distinct distance eigenvalues has order at most 23c − 21, giving n ≤ 48 for tricyclic graphs (c = 3, tightened to n ≤ 29 by per-skeleton optimization). Of the 15 connected tricyclic multigraph skeletons, 7 have at least two loops and are excluded by Lemma 3.6; an exact finite search over the remaining 8 skeletons (153,703 candidate graphs in paired C/Python scripts and 142,127 symmetry-reduced graphs in an independent Python checker, plus a path-bound-free check of all 15 skeletons up to 16 core vertices covering 179,164 graphs with at most one pendant vertex) finds only K₄ (two distinct distance eigenvalues) and K_(2, 4) (three). We also record the classical distance spectrum of K_(2, k) (k ≥ 2) and determine the exact number of distinct distance eigenvalues under all three elementary perturbations: adding u₁u₂ across the 2-part yields exactly four, attaching a pendant vertex yields exactly five, and deleting one edge u₁v₁ yields exactly four at k = 2 and exactly five for every k ≥ 3. Finally, we enumerate the tetracyclic (c = 4) skeleton space (111 total skeletons, 53 surviving with at most one loop) and note both known tetracyclic examples K_(2, 5) and K_(3, 3).

Open question. Determine all connected tetracyclic (c = 4) graphs with exactly three distinct distance eigenvalues. Two examples are K_(2, 5), with distance spectrum 5+√(19), 5-√(19), [-2]^5, and K_(3, 3), for which D = 2(J − I) − A has spectrum {7, 1, [−2]⁴}. Are there others among the graphs arising from the 53 surviving tetracyclic skeletons of Table (in the paper)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tricyclic-three-distance-eigenvalues-reproduction-1.0.3.zip |  | `27bac4f3e5305a72dca039037681ff80f8d225565ac900e1193c8d4f9b32b5d8` | [Zenodo](https://zenodo.org/records/25803209/files/tricyclic-three-distance-eigenvalues-reproduction-1.0.3.zip?download=1) |
| Jung_2026_tricyclic-three-distance-eigenvalues.pdf |  | `0df8c4405f5466df5b1d81e896296de6c29f5ab6b78f593e17c132eb86ce0596` | [Zenodo](https://zenodo.org/records/25803209/files/Jung_2026_tricyclic-three-distance-eigenvalues.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `TricyclicDistance.lean`, `check_independent_tricyclic_distance.py`, `main.tex`, `raw`, `tricyclic_distance_search.c`, `tricyclic_distance_search.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TricyclicDistance.lean`: `'HayatKhanTricyclic.k4_only_two_distance_eigenvalues' does not depend on any axioms`
- `tricyclic_distance_search.c` (-O0, -O3): `TOTAL_FNV1A_64=af6db3e886cbfeb8`
- `check_independent_tricyclic_distance.py` (-ISB, -ISBO): `CHECKS PASS`
- `tricyclic_distance_search.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=af6db3e886cbfeb8`
- `verify_tetracyclic_and_k2k.py` (-ISB, -ISBO): `PASS C3=15/8 C4=111/53(surv_v=1:0,2:2,3:8,4:17,5:16,6:10) SHARPNESS_C9_OK(val=-1) K2K_EXACT_PASS(checks=92) C4_EXAMPLES_`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25803209](https://doi.org/10.5281/zenodo.25803209) |
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25798240](https://doi.org/10.5281/zenodo.25798240) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652039](https://doi.org/10.5281/zenodo.25652039) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622521](https://doi.org/10.5281/zenodo.25622521) |

## Cite

```bibtex
@misc{jung25622520,
  author = {Jung, Henry Chan},
  title = {Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25803209}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
