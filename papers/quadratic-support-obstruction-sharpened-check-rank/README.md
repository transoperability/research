# Quadratic Support Obstruction and Sharpened Check-Rank Bounds for Binary Triorthogonal Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-01 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25861585](https://doi.org/10.5281/zenodo.25861585) · [All versions: 10.5281/zenodo.25733822](https://doi.org/10.5281/zenodo.25733822) · [Zenodo record](https://zenodo.org/records/25861585)

**Keywords:** binary triorthogonal codes, Reed--Muller codes, classical redundancy, Griesmer bound, quadratic forms, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Peifeng Lin’s classical-redundancy pairing bound for binary triorthogonal codes (arXiv:2612.41005v1), we sharpen the pairing rank, the X-check rank floor, and the resulting length lower bounds across three distance regimes. First, intersecting Lin’s zero-diagonal pairing matrices with Sym₀(k, 𝔽₂) of dimension C(k, 2) gives σ ≥ r₂(k, d_(Z)) − C(k, 2), raising the conditional fixed-k length slope from (7 − 3 ⋅ 2^(1 − k))d_(Z) to (8 − 4 ⋅ 2^(1 − k))d_(Z) under Griesmer redundancy. Second, a Boolean complement identity forces h ≥ 3 for d_(Z) ≥ 2, closing Lin’s two-qubit shortfall directly inside Proposition 1 while recovering a bound already known from Li and Zhang–Liu. Third, Reed–Muller polynomial lifting forces h ≥ 6 for k ≥ 2, d_(Z) ≥ 3 (two checks above Li’s h ≥ d_(Z) + 1 at d_(Z) = 3), an alternating-Gram bound forces h ≥ 7 for k ∈ {22, …, 26} and d_(Z) = 3, and a quadratic support obstruction rules out deg_(ANF)(g₀) ≤ 2 for all h ≥ 4 when d_(Z) ≥ 4—proved uniformly via a line-parity identity on 𝔽₂^(h)/⟨p⟩ and corroborated exhaustively for all Dickson canonical forms through h = 8—forcing h ≥ 7 for all k ≥ 1, d_(Z) ≥ 4 (and forcing g₀(0) = 0 whenever 2deg_(ANF)(g₀) < h, including every cubic g₀ ∈ RM(3, 7)). Pure-integer Python and float-free ISO C99 verifiers certify the finite tables and witnesses below, including all 512 Dickson canonical forms at h = 6 (1,024 at h = 7 and 2,560 at h = 8 in the extended Python check), and eight concrete codes including h = 6, n = 63, d_(Z) = 3 sharpness witnesses for h.

Open question. (1) Does there exist a binary triorthogonal code with h = 7, k = 1, d_(Z) ≥ 4 (necessarily having deg_(ANF)(g₀) = 3 and g₀(0) = 0 in the RM(3, 7) lifting model by Theorem (in the paper) and Corollary (in the paper)), or does a cubic support obstruction force h ≥ 8? (2) Does h ≥ r₂(k, d_(Z)) + 2 hold for every binary triorthogonal code with k ≥ 1, d_(Z) ≥ 2, or does a counterexample exist at h = 6, k ∈ {12, …, 21}, d_(Z) = 3? Start here. Run python3 -I verify_triorthogonal_bounds.py from the top directory of the companion archive to reproduce the canonical verification output ending in ALL_4_PARTS_VERIFIED PASS; extend H6_63_4_3 by searching for additional RM(3, 6) …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_quadratic-support-obstruction-sharpened-check-rank.pdf](Jung_2026_quadratic-support-obstruction-sharpened-check-rank.pdf) | 150,918 | `b281913b9c4e7da30f5682fa79ee1107c0dce32eb2053463100b452269115394` | [Zenodo](https://zenodo.org/records/25861585/files/Jung_2026_quadratic-support-obstruction-sharpened-check-rank.pdf?download=1) |
| quadratic-support-obstruction-sharpened-check-rank-reproduction-1.0.4.zip | 184,288 | `70d801e20246ec954c50e065e506966673c7f9b06ff884c277f3977567435ddb` | [Zenodo](https://zenodo.org/records/25861585/files/quadratic-support-obstruction-sharpened-check-rank-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `triorthogonal_bounds.lean`, `verify_triorthogonal_bounds.c`, `verify_triorthogonal_bounds.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `triorthogonal_bounds.lean`: `'TriorthogonalBounds.t16_k1_h3_impossibility_finite' does not depend on any axioms`
- `verify_triorthogonal_bounds.c` (-O0, -O3): `ALL_4_PARTS_VERIFIED PASS`
- `verify_triorthogonal_bounds.py` (-ISB, -ISBO): `ALL_4_PARTS_VERIFIED PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-01 | [10.5281/zenodo.25861585](https://doi.org/10.5281/zenodo.25861585) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25742172](https://doi.org/10.5281/zenodo.25742172) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25739473](https://doi.org/10.5281/zenodo.25739473) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25735156](https://doi.org/10.5281/zenodo.25735156) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25733823](https://doi.org/10.5281/zenodo.25733823) |

## Cite

```bibtex
@misc{jung25733822,
  author = {Jung, Henry Chan},
  title = {Quadratic Support Obstruction and Sharpened Check-Rank Bounds for Binary Triorthogonal Codes},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25861585}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
