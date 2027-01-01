# Biregular Counterexamples, One-Odd-Cycle Classification, and Exact Dumbbell Maximum Linear Arrangement

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25858892](https://doi.org/10.5281/zenodo.25858892) · [All versions: 10.5281/zenodo.25857426](https://doi.org/10.5281/zenodo.25857426) · [Zenodo record](https://zenodo.org/records/25858892)

**Keywords:** maximum linear arrangement, biregular bipartite graphs, one-odd-cycle graphs, dumbbell graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve two open problems completely and one partially from Meiping Xu’s preprint Tight Bounds and Extremal Structures for the Maximum Linear Arrangement of Bicyclic Graphs (arXiv:2612.47754v1), while refuting and sharply repairing its unrestricted biregular equality proposition. First, for Open Problem 1, we prove that every connected simple non-biregular bipartite graph satisfies S(G) ≥ ⌈mn/2⌉ + 1, answering Xu’s non-biregular question strictly in the negative. Second, while every connected d-regular bipartite graph satisfies S(G) = mn/2 = dh² over all permutations, unbalanced connected biregular bipartite graphs (a < b) can strictly exceed mn/2 via non-block arrangements: every connected biregular bipartite graph on n ≤ 9 vertices attains mn/2, and the 10-vertex (3, 2)-biregular twin-cluster graph Cluster₂(2) (S = 64 > 60) is the unique minimum-order counterexample. Third, we establish the sharp universal biregular sandwich (mn)/(2) ≤ S(G) ≤ m(a+3b)+δ_par4 < (3)/(4)mn for all 1 ≤ a ≤ b, showing that the infinite family Cluster₂(k) approaches the upper bound within additive constant 2 and achieves sup_(G)S(G)/(mn/2) = 3/2. Fourth, settling Open Problem 2, a connected simple graph with exactly one odd cycle attains S(G) = ⌈ ((m-1)(n-1))/(2) + n - 1 ⌉ if and only if G ≅ C_(2r + 1) (r ≥ 1) or G ≅ C₃ + e. Fifth, settling Open Problem 3, we prove the exact closed-form MaxLA of every dumbbell graph D(a, b, L) (a, b ≥ 3, L ≥ 1) across all five parity classes of (ν, n mod 2), recovering Xu’s isolated values S(D(3, 3, 1)) = 21 and S(D(3, 4, 1)) = 30. The finite checks listed in Section 6 are verified by a standalone pure-integer Python script; the universal statements rest on the written proofs.

Open question. Internal dichotomy for unbalanced biregular bipartite graphs: Among connected (d_(A), d_(B))-biregular bipartite graphs with a < b, what exact graph-structural or cut-expansion condition separates equality graphs (such as the n = 9 (3, 6) graph and sub(K₄) at n = 10) from strict-excess graphs (such as Cluster₂(2) at n = 10 and sub(K₅), sub(K_(3, 3)), sub(Prism) at n = 15)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_biregular-counterexamples-one-odd-cycle-classification.pdf](Jung_2026_biregular-counterexamples-one-odd-cycle-classification.pdf) | 150,054 | `d091780be3703b8508575ac486886f56c421812d040a36847516253585fc1881` | [Zenodo](https://zenodo.org/records/25858892/files/Jung_2026_biregular-counterexamples-one-odd-cycle-classification.pdf?download=1) |
| biregular-counterexamples-one-odd-cycle-classification-reproduction-1.0.1.zip | 170,008 | `6de7d9792a68a796b3d11919141d5749e341aa927a5ecb07580ba8e8f9ab5ce1` | [Zenodo](https://zenodo.org/records/25858892/files/biregular-counterexamples-one-odd-cycle-classification-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_maxla_bipartite_bicyclic.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_maxla_bipartite_bicyclic.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_MAXLA_BIPARTITE_BICYCLIC`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25858892](https://doi.org/10.5281/zenodo.25858892) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25857427](https://doi.org/10.5281/zenodo.25857427) |

## Cite

```bibtex
@misc{jung25857426,
  author = {Jung, Henry Chan},
  title = {Biregular Counterexamples, One-Odd-Cycle Classification, and Exact Dumbbell Maximum Linear Arrangement},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858892}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
