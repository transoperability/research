# Eleven-Vertex Trees Switch Defect-Ratio Profiles via Isolated Degree-2 Inclusion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25683731](https://doi.org/10.5281/zenodo.25683731) · [All versions: 10.5281/zenodo.25454660](https://doi.org/10.5281/zenodo.25454660) · [Zenodo record](https://zenodo.org/records/25683731)

**Keywords:** trees, profile switching, defect ratio unimodality, shifted-polynomial certificates, degree-2 inclusion, extremal classification, B2AGI, Transoperability, Theory of Transoperability, ToT, degree-$2$ inclusion

## Abstract

Answering the open question of whether any tree on at most 12 vertices can switch between two distinct globally strictly U-shaped defect-ratio profiles at â = 3, we discover that the smallest known tree order in this series drops from n = 13 (achieved by the two-hub tree T_(13, 12) at c = 7) to n = 11—matching the smallest known C₄-free switching witness G_(11, 12) (n = 11, e = 12, c = 7) in the series with two fewer edges; exact factorization of the local conditions together with the tree degree budget rules out all local U-shaped markings for c ≥ 43 at n ≤ 10 and c ≥ 57 at n = 11, and post-release exhaustive checks over the remaining finite gaps (c ∈ {41, 42} for n ≤ 10 and c ∈ {20, …, 56} for n = 11) confirm that n = 11 is the absolute minimum tree order with exact switching window 10 ≤ c ≤ 19. At uniform weight c = 10, an exhaustive classification of all 235 non-isomorphic trees on 11 vertices isolates precisely three profile-switching trees: the forked spider T_(11, 10)⁽¹⁾, the double-leg spider T_(11, 10)⁽²⁾, and the single-leg broom T_(11, 10)⁽³⁾. All three switch between the exact same pair of globally strictly U-shaped profiles via isolated degree-2 inclusion: adding a single degree-2 vertex whose neighbors lie outside the marked set transforms the single-hub profile 𝒟₁ = (6, 10, 11) (C = 6) into 𝒟₂ = (2, 6, 10, 11) (C = 7), lowering R(2) from (23)/(6) to (116)/(35) while preserving strict global U-shape on all of ℤ_(≥ 2). Both profiles are certified globally by explicit monic degree-16 polynomials in u = a − 3 with strictly positive integer coefficients, and the verifier certifies the full quadratic window 10 ≤ c ≤ 19 for the trio’s base markings. Exhaustive evaluation over all 2¹¹ − 2 = 2046 proper non-empty subsets of each tree shows that T_(11, 10)⁽¹⁾ and T_(11, 10)⁽²⁾ each admit 6 strictly U-shaped markings (4 of 𝒟₁, 2 of 𝒟₂, up to d = 1 slots), whereas T_(11, 10)⁽³⁾ is strictly rigid with exactly 2 markings (1 of each profile). We also prove that n = 11 is sharp for this mechanism in the following configuration: a C₄-free graph containing a degree-6 hub, a pendant edge {u, w} with deg (u) = 2, and a further degree-2 vertex z, with no other adjacencies among the hub, u, w and z, has at least 11 vertices. We further verify zero switching trees on 3 ≤ n ≤ 10 across all 199 trees for c ∈ {3, …, 40} and on n = 11 across all 235 trees for c ∈ {3, …, 9}.

Open question. Unrestricted minimum C₄-free order. Can any connected C₄-free graph on n ≤ 10 vertices switch between two distinct globally strictly U-shaped profiles at â = 3? (The tree case is now closed by Remark (in the paper): no tree on n ≤ 10 switches at any c ≥ 3, and the n = 11 switching classification across all c ≥ 3 is exactly the trio for 10 ≤ c ≤ 19 and empty otherwise; general C₄-free graphs have degree budget ∑_(v)(deg v − 1) = 2e − n, so the tree cutoff does not directly apply.)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_eleven-vertex-trees-switch-defect-ratio.pdf |  | `0ef008108140580b9b7acf11664eaa09891c0a0a05e81873e52e3c021ad18ab8` | [Zenodo](https://zenodo.org/records/25683731/files/Jung_2026_eleven-vertex-trees-switch-defect-ratio.pdf?download=1) |
| eleven-vertex-trees-switch-defect-ratio-reproduction-1.0.5.zip |  | `e5c13a597ad27bead49b631a9b1905216b67e11f8198cc45d8deac4ae07c5227` | [Zenodo](https://zenodo.org/records/25683731/files/eleven-vertex-trees-switch-defect-ratio-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h122.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h122.py` (-ISB, -ISBO): `checks=170 errors=0 STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25683731](https://doi.org/10.5281/zenodo.25683731) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25676313](https://doi.org/10.5281/zenodo.25676313) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25669841](https://doi.org/10.5281/zenodo.25669841) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25634808](https://doi.org/10.5281/zenodo.25634808) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25513481](https://doi.org/10.5281/zenodo.25513481) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25454661](https://doi.org/10.5281/zenodo.25454661) |

## Cite

```bibtex
@misc{jung25454660,
  author = {Jung, Henry Chan},
  title = {Eleven-Vertex Trees Switch Defect-Ratio Profiles via Isolated Degree-2 Inclusion},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25683731}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
