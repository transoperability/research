# Minimum Longest Common Subsequence of Three-Symbol Permutation Blocks: Explicit Upper Witnesses, Two-Step Induction, and Finite Base Audits

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-22 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25504233](https://doi.org/10.5281/zenodo.25504233) · [All versions: 10.5281/zenodo.25453368](https://doi.org/10.5281/zenodo.25453368) · [Zenodo record](https://zenodo.org/records/25504233)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, longest common subsequence, permutation blocks, ternary alphabet, superadditivity, extremal combinatorics, exact verification

## Abstract

Let L(a, b) denote the minimum length of a longest common subsequence (LCS) between a concatenation of a permutations of {0, 1, 2} and a concatenation of b permutations of {0, 1, 2}, with 1 ≤ a ≤ b. We assemble a self-contained conditional determination of L(a, b) across all positive integer pairs (a, b). (i) We construct explicit word pairs attaining the closed-form upper bound G(a, b)—defined as min (3a, b) when b ≥ 3(a − 1), and as a + ⌊2b/3⌋ otherwise except at the four points (3, 3), (4, 6), (5, 6), (6, 6) where G equals 4, 7, 8, 9—and prove the validity of the cyclic boundary-saturation construction by induction. (ii) We prove two complementary unbounded lower-bound inductions: a two-step induction starting from the 120-point grid 1 ≤ a ≤ b ≤ 15 that uses only the increments (1, 3) and (9, 9), and an alternative uniform residue-class strong induction on a + b. (iii) We report an exact, independent bit-parallel LCS state-enumeration replay confirming the three non-elementary base bounds L(4, 5) ≥ 7, L(5, 9) ≥ 11, and L(6, 9) ≥ 12 (9,288 normalized first strings and 15,474,900 block transitions with zero counterexamples), alongside direct dynamic-programming verification of all 465 upper witnesses for 1 ≤ a ≤ b ≤ 30 and all 17 single-seed deletions in the 120-point closure. Ten of the thirteen non-elementary input lower bounds remain conditional inputs awaiting separate independent verification; we explicitly delineate which statements are proved here, which are exhaustively replayed, and which remain conditional.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_minimum-longest-common-subsequence-three-symbol.pdf](Jung_2026_minimum-longest-common-subsequence-three-symbol.pdf) | 102,134 | `13f0b39e7d61888eca29b377a95fd3449b26061443533d289139148c3fe9f191` | [Zenodo](https://zenodo.org/records/25504233/files/Jung_2026_minimum-longest-common-subsequence-three-symbol.pdf?download=1) |
| minimum-longest-common-subsequence-three-symbol-reproduction-1.0.2.zip | 115,617 | `2e31a32243f143c5b0bb4b1d03b583d5be08e952b9a2bc33776bb2de599ecd1a` | [Zenodo](https://zenodo.org/records/25504233/files/minimum-longest-common-subsequence-three-symbol-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_ternary_lcs.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `base_replay.py` (-ISB, -ISBO): `base 6 9 11 7776 238 13758630`
- `verify_ternary_lcs.py` (-ISB, -ISBO): `VERIFIER_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25504233](https://doi.org/10.5281/zenodo.25504233) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25453369](https://doi.org/10.5281/zenodo.25453369) |

## Cite

```bibtex
@misc{jung25453368,
  author = {Jung, Henry Chan},
  title = {Minimum Longest Common Subsequence of Three-Symbol Permutation Blocks: Explicit Upper Witnesses, Two-Step Induction, and Finite Base Audits},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25504233}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
