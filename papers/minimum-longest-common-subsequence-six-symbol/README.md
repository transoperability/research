# Minimum Longest Common Subsequence of Six-Symbol Permutation Blocks: Lower-Bound Verification Through Row m = 17

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.4.3 · 2026-12-28 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25719301](https://doi.org/10.5281/zenodo.25719301) · [All versions: 10.5281/zenodo.25458203](https://doi.org/10.5281/zenodo.25458203) · [Zenodo record](https://zenodo.org/records/25719301)

**Keywords:** longest common subsequence, permutation blocks, exact integer verification, finite search, superadditivity, deletion channel reconstruction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let L(q; m, M) denote the minimum length of a longest common subsequence between a sequence of m concatenated permutations of {0, 1, …, q − 1} and a sequence of M concatenated permutations of the same alphabet (word lengths qm and qM). This paper documents exact integer finite-search computations for q = 6 implemented in six standalone Python standard-library checkers (verify_q6_12_18.py through verify_q6_row17.py). Relative to stored reference tables audited for symmetry, monotonicity, and 2-way superadditivity (without a bundled table-generator script), the reduced-search checks record the lower-bound side (zero witnesses at t = val − 1) for align* L(6; 12, 18) &≥ 27, & L(6; 13, M) &≥ M + 10 (13 ≤ M ≤ 18), L(6; 14, M) &≥ M + 11 (14 ≤ M ≤ 18), & L(6; 15, M) &≥ M + 12 (15 ≤ M ≤ 18), L(6; 16, M) &≥ M + 13 (16 ≤ M ≤ 18), & L(6; 17, M) &≥ M + 14 (17 ≤ M ≤ 18), align* together with saturation 6m at M = 6m (e.g., 102 at (m, M) = (17,102)). Matching upper-bound witness pairs are given by the cyclic construction u = (0, 1, 2, 3, 4, 5)^(m) against v whose b-th block is (5 + b − j mod 6)_(j = 0)⁵ (implemented as build_cyc_plus in the bundled checkers), achieving LCS = 27 at (12, 18), M + 10 through M + 14 on rows 13–17, and 33 at (18, 18); the upper brackets are therefore unconditional, and equality remains conditional only on the stored-table lower-bound searches. Row-16 and row-17 full-search counts reported in Section 3 reflect prior parallel execution records whose complete logs are not bundled; in this revision, the audit modes of verify_q6_row16.py and verify_q6_row17.py are re-verified in dual mode (-I -B and -I -B -O) alongside negative controls (--negative) and strict CLI rejection (--case bogus). All verifier tokens have been updated to reflect finite-range, table-conditional checks rather than infinite-ray or unconditional claims. The infinite extension is not claimed here.

Open question. Is L(6; 18, 18) equal to 32 or 33? Deciding this requires either a reduced-search exclusion of all t = 32 witnesses (raising the stored lower bracket [32, 33] to 33; superadditivity splits alone cap at 32, e.g. (17, 17) + (1, 1) and (16, 16) + (2, 2)) or an explicit witness pair with LCS = 32 beating the cyclic construction. What is the algebraic reason behind the optimality (or near-optimality) of the cyclic shift construction?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| minimum-longest-common-subsequence-six-symbol-reproduction-1.4.3.zip |  | `20ae89b0a744ed09f83afb5fe7ab8e08dbe3ae897524cbbb674c91dc697bc5c6` | [Zenodo](https://zenodo.org/records/25719301/files/minimum-longest-common-subsequence-six-symbol-reproduction-1.4.3.zip?download=1) |
| Jung_2026_minimum-longest-common-subsequence-six-symbol.pdf |  | `aebae58e052e4db7b98ed0e19404133f06b1afaf644ab4df9f85e49c7ce92983` | [Zenodo](https://zenodo.org/records/25719301/files/Jung_2026_minimum-longest-common-subsequence-six-symbol.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_q6_12_18.log`, `verify_q6_12_18.py`, `verify_q6_row13.log`, `verify_q6_row13.py`, `verify_q6_row14.log`, `verify_q6_row14.py`, `verify_q6_row15.log` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_q6_12_18.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`
- `verify_q6_row13.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`
- `verify_q6_row14.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`
- `verify_q6_row15.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`
- `verify_q6_row16.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`
- `verify_q6_row17.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.4.3 | 2026-12-28 | [10.5281/zenodo.25719301](https://doi.org/10.5281/zenodo.25719301) |
| 1.4.2 | 2026-12-26 | [10.5281/zenodo.25646607](https://doi.org/10.5281/zenodo.25646607) |
| 1.4.1 | 2026-12-26 | [10.5281/zenodo.25634025](https://doi.org/10.5281/zenodo.25634025) |
| 1.4.0 | 2026-12-25 | [10.5281/zenodo.25621868](https://doi.org/10.5281/zenodo.25621868) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25554504](https://doi.org/10.5281/zenodo.25554504) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25527612](https://doi.org/10.5281/zenodo.25527612) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25501801](https://doi.org/10.5281/zenodo.25501801) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25458204](https://doi.org/10.5281/zenodo.25458204) |

## Cite

```bibtex
@misc{jung25458203,
  author = {Jung, Henry Chan},
  title = {Minimum Longest Common Subsequence of Six-Symbol Permutation Blocks: Lower-Bound Verification Through Row m = 17},
  year = {2026},
  version = {1.4.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25719301}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
