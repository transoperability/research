# Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25622521](https://doi.org/10.5281/zenodo.25622521) · [All versions: 10.5281/zenodo.25622520](https://doi.org/10.5281/zenodo.25622520) · [Zenodo record](https://zenodo.org/records/25622521)

**Keywords:** distance matrix, distance eigenvalues, tricyclic graphs, complete bipartite graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve Problem 5.1 of Hayat and Khan (arXiv:2612.32925v1, Section 5, p. 14) by proving that the unique connected tricyclic graph with exactly three distinct distance eigenvalues is the complete bipartite graph K_(2, 4), whose distance spectrum is 4 + 2√(3), 4 - 2√(3), [-2]^4. The proof rests on a general structural obstruction for connected graphs with three distinct distance eigenvalues: using the rank-one identity D² − sD + pI = αα^(⊤) of Koolen, Hayat, and Iqbal, we prove that every path P = x₀x₁…x_(L) whose internal vertices have degree 2 satisfies L ≤ 4 or L + d_(out)(x₀, x_(L)) ≤ 9, where d_(out) is the x₀–x_(L) distance avoiding the interior of P. Combined with the leaf and attached-cycle lemmas of Hayat and Khan (Corollary 3.3, Lemma 3.4, and Lemma 3.6), this path-length bound implies that every connected c-cyclic graph (c ≥ 2) with three distinct distance eigenvalues has order at most 23c − 21, giving n ≤ 48 for tricyclic graphs (c = 3). Of the 15 connected tricyclic multigraph skeletons, 7 have at least two loops and are excluded by Lemma 3.6; an exact finite search over the remaining 8 skeletons (153,703 candidate graphs in paired C/Python scripts and 142,127 symmetry-reduced graphs in an independent Python checker, plus an unconditional check of all 15 skeletons up to 16 core vertices covering 179,164 graphs) finds only K₄ (two distinct distance eigenvalues) and K_(2, 4) (three). We also record the classical distance spectrum of K_(2, k) and prove that adding an edge across the 2-part or attaching a pendant vertex breaks the three-eigenvalue property for k ≥ 3 (verified computationally for k = 3, …, 8).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tricyclic-three-distance-eigenvalues-reproduction-1.0.0.zip | 216,157 | `145cf10e6b30d81dce3d9818329d575737e3b21228d74f140fdd795e37d144bd` | [Zenodo](https://zenodo.org/records/25622521/files/tricyclic-three-distance-eigenvalues-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_tricyclic-three-distance-eigenvalues.pdf](Jung_2026_tricyclic-three-distance-eigenvalues.pdf) | 156,552 | `062cfc0529d654e9042305f1f0e5cf55c9d759eed2dc08ad153908278c2a52ff` | [Zenodo](https://zenodo.org/records/25622521/files/Jung_2026_tricyclic-three-distance-eigenvalues.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `TricyclicDistance.lean`, `check_independent_tricyclic_distance.py`, `main.tex`, `raw`, `tricyclic_distance_search.c`, `tricyclic_distance_search.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TricyclicDistance.lean`: `'HayatKhanTricyclic.k4_only_two_distance_eigenvalues' does not depend on any axioms`
- `tricyclic_distance_search.c` (-O0, -O3): `TOTAL_FNV1A_64=af6db3e886cbfeb8`
- `check_independent_tricyclic_distance.py` (-ISB, -ISBO): `CHECKS PASS`
- `tricyclic_distance_search.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=af6db3e886cbfeb8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622521](https://doi.org/10.5281/zenodo.25622521) |

## Cite

```bibtex
@misc{jung25622520,
  author = {Jung, Henry Chan},
  title = {Connected Tricyclic Graphs with Exactly Three Distinct Distance Eigenvalues},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25622521}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
