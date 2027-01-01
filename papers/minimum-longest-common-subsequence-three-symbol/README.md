# Minimum Longest Common Subsequence of Ternary Permutation Blocks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-31 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25819403](https://doi.org/10.5281/zenodo.25819403) · [All versions: 10.5281/zenodo.25453368](https://doi.org/10.5281/zenodo.25453368) · [Zenodo record](https://zenodo.org/records/25819403)

**Keywords:** longest common subsequence, permutation blocks, ternary alphabet, superadditivity, extremal combinatorics, exact verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let L(a, b) denote the minimum length of a longest common subsequence (LCS) between a concatenation of a permutations of {0, 1, 2} and a concatenation of b permutations of {0, 1, 2}, with 1 ≤ a ≤ b. We assemble a conditional determination of L(a, b) across all positive integer pairs (a, b), unconditional for the entire strip a ≤ 10 (all b ≥ a) as well as on 1 ≤ a ≤ b ≤ 11. (i) We construct explicit word pairs attaining the closed-form upper bound G(a, b)—defined as min (3a, b) when b ≥ 3(a − 1), and as a + ⌊2b/3⌋ otherwise except at the four points (3, 3), (4, 6), (5, 6), (6, 6) where G equals 4, 7, 8, 9—and prove the validity of the cyclic boundary-saturation construction by induction. (ii) We prove two complementary unbounded lower-bound inductions: a two-step induction starting from the 120-point grid 1 ≤ a ≤ b ≤ 15 that uses only the increments (1, 3) and (9, 9), and an alternative uniform residue-class strong induction on a + b with all exceptional, derived, and boundary cases stated explicitly. (iii) Using the bundled strict C99 bit-parallel LCS state-enumeration replayer, nine non-elementary base bounds—(4, 5) ≥ 7, (5, 5) ≥ 8, (5, 9) ≥ 11, (6, 9) ≥ 12, (7, 8) ≥ 12, (7, 9) ≥ 13, (8, 8) ≥ 13, (8, 9) ≥ 14, and (9, 9) ≥ 15—are confirmed (2,343,384 normalized first strings and 9,424,353,198 block transitions with zero counterexamples; the first eight were re-executed in Version 1.0.4-rc1 and (9, 9) during post-release review; (4, 5) and the negative control were smoke-tested in Version 1.0.6-rc1), alongside an exhaustive check of all 216 normalized pairs for L(2, 2) ≥ 3, direct dynamic-programming verification of all 465 upper witnesses for 1 ≤ a ≤ b ≤ 30, and all 17 single-seed deletions in the 120-point closure. Only four of the thirteen non-elementary input lower bounds—(11, 12), (12, 12), (14, 15), and (15, 15)—remain conditional inputs; in particular, L(a, b) = G(a, b) holds unconditionally for all a ≤ 10 and all b ≥ a, for a = 11 with b = 11 or b ≥ 14, and for a = 12 with b ≤ 13 (b ≠ 12), b = 14, or b ≥ 17.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_minimum-longest-common-subsequence-three-symbol.pdf |  | `565954da64a586fd05a95dce91d27eedd65e9c6b208af03fd3ed770c7752ad65` | [Zenodo](https://zenodo.org/records/25819403/files/Jung_2026_minimum-longest-common-subsequence-three-symbol.pdf?download=1) |
| minimum-longest-common-subsequence-three-symbol-reproduction-1.0.6.zip |  | `df923fd34e91db2b32f9fe807f9f30b2d43af62ba89edb450a75f986a2cfdaa4` | [Zenodo](https://zenodo.org/records/25819403/files/minimum-longest-common-subsequence-three-symbol-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_ternary_lcs.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `replay2.c`: `compiled, no output`
- `base_replay.py` (-ISB, -ISBO): `base 6 9 11 7776 238 13758630`
- `verify_ternary_lcs.py` (-ISB, -ISBO): `VERIFIER_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25819403](https://doi.org/10.5281/zenodo.25819403) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25774781](https://doi.org/10.5281/zenodo.25774781) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25770120](https://doi.org/10.5281/zenodo.25770120) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25723301](https://doi.org/10.5281/zenodo.25723301) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25504233](https://doi.org/10.5281/zenodo.25504233) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25453369](https://doi.org/10.5281/zenodo.25453369) |

## Cite

```bibtex
@misc{jung25453368,
  author = {Jung, Henry Chan},
  title = {Minimum Longest Common Subsequence of Ternary Permutation Blocks},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25819403}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
