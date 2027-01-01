# Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25652039](https://doi.org/10.5281/zenodo.25652039) · [All versions: 10.5281/zenodo.25622520](https://doi.org/10.5281/zenodo.25622520) · [Zenodo record](https://zenodo.org/records/25652039)

**Keywords:** distance matrix, distance eigenvalues, tricyclic graphs, complete bipartite graphs, spectral graph theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve Problem 5.1 of Hayat and Khan (arXiv:2612.32925v1, Section 5, p. 14) by proving that the unique connected tricyclic graph with exactly three distinct distance eigenvalues is the complete bipartite graph K_(2, 4), whose distance spectrum is 4 + 2√(3), 4 - 2√(3), [-2]^4. The proof rests on a general structural obstruction for connected graphs with three distinct distance eigenvalues: using the rank-one identity D² − sD + pI = αα^(⊤) of Koolen, Hayat, and Iqbal, we prove that every path P = x₀x₁…x_(L) whose internal vertices have degree 2 satisfies L ≤ 4 or L + d_(out)(x₀, x_(L)) ≤ 9, where d_(out) is the x₀–x_(L) distance avoiding the interior of P. Combined with the leaf and attached-cycle lemmas of Hayat and Khan (Corollary 3.3, Lemma 3.4, and Lemma 3.6), this path-length bound implies that every connected c-cyclic graph (c ≥ 2) with three distinct distance eigenvalues has order at most 23c − 21, giving n ≤ 48 for tricyclic graphs (c = 3). Of the 15 connected tricyclic multigraph skeletons, 7 have at least two loops and are excluded by Lemma 3.6; an exact finite search over the remaining 8 skeletons (153,703 candidate graphs in paired C/Python scripts and 142,127 symmetry-reduced graphs in an independent Python checker, plus a check of all 15 skeletons up to 16 core vertices covering 179,164 graphs, unconditional on the path bound and Lemma 3.6 (still assuming at most one pendant vertex)) finds only K₄ (two distinct distance eigenvalues) and K_(2, 4) (three). We also record the classical distance spectrum of K_(2, k) and prove that adding an edge across the 2-part or attaching a pendant vertex breaks the three-eigenvalue property for k ≥ 3 (verified computationally for k = 3, …, 8).

Open question. Determine all connected tetracyclic (c = 4) graphs with exactly three distinct distance eigenvalues. Does any non-K_(2, 5) example exist at c = 4? Start here. Extend skeletons() in check_independent_tricyclic_distance.py from e = v + 2 (1 ≤ v ≤ 4) to e = v + 3 (1 ≤ v ≤ 6) to count all connected tetracyclic skeletons with at most one loop and profile the resulting symmetry-reduced search space.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tricyclic-three-distance-eigenvalues-reproduction-1.0.1.zip | 221,146 | `32d14360d2faaa6363c7dbe2a01d2518ec125fe174bf307ef330c5c7fa56126f` | [Zenodo](https://zenodo.org/records/25652039/files/tricyclic-three-distance-eigenvalues-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_tricyclic-three-distance-eigenvalues.pdf](Jung_2026_tricyclic-three-distance-eigenvalues.pdf) | 159,152 | `7a684e79d7592bd17ae48d183c6b0c6e071a6f9a573adcbb0055a349b3b5e8f0` | [Zenodo](https://zenodo.org/records/25652039/files/Jung_2026_tricyclic-three-distance-eigenvalues.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `TricyclicDistance.lean`, `check_independent_tricyclic_distance.py`, `main.tex`, `raw`, `tricyclic_distance_search.c`, `tricyclic_distance_search.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TricyclicDistance.lean`: `'HayatKhanTricyclic.k4_only_two_distance_eigenvalues' does not depend on any axioms`
- `tricyclic_distance_search.c` (-O0, -O3): `TOTAL_FNV1A_64=af6db3e886cbfeb8`
- `check_independent_tricyclic_distance.py` (-ISB, -ISBO): `CHECKS PASS`
- `tricyclic_distance_search.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=af6db3e886cbfeb8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652039](https://doi.org/10.5281/zenodo.25652039) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622521](https://doi.org/10.5281/zenodo.25622521) |

## Cite

```bibtex
@misc{jung25622520,
  author = {Jung, Henry Chan},
  title = {Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25652039}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
