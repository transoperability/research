# Global Minimum Edge Counts and Monotone Cyclomatic-Excess Collapse for Non-Monotone Uniform Blow-Up Defect Ratios

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25445742](https://doi.org/10.5281/zenodo.25445742) · [All versions: 10.5281/zenodo.25445741](https://doi.org/10.5281/zenodo.25445741) · [Zenodo record](https://zenodo.org/records/25445742)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, $C_4$-free graphs, blow-up defect ratio, edge minimality, cyclomatic excess, exact rational certification

## Abstract

For an unbalanced blow-up G(k) of a finite simple loopless connected C₄-free graph G = (V, E) with minimum degree δ(G) ≥ 1 and uniform two-valued weights k ∈ {1, c}^(V) (c ≥ 3), the defect ratio R_(G, k)(a) = D_(twin)(a)/D_(block)(a) can exhibit globally strictly U-shaped non-monotonicity on ℤ_(≥ 2) with unique minimum â = 3. The exact minimum base order n_(min)(c) was previously determined for every integer c ≥ 3, establishing n_(min)(3) = 14, n_(min)(4) = 12, n_(min)(5) = 11, n_(min)(c) = 10 (6 ≤ c ≤ 9), n_(min)(c) = 9 (10 ≤ c ≤ 19), n_(min)(c) = 10 (20 ≤ c ≤ 31), n_(min)(32) = 11, and n_min(c)=4+√(c+4) (c ≥ 33). However, the exact minimum edge count e_(min)(c) remained open for c ∈ {4, 5, 6}, where the previously known c = 4 witness G₁₂⁽⁴⁾ used 14 edges. We resolve e_(min)(c) completely for every integer c ≥ 3, simultaneously over all base orders n and at n = n_(min)(c). First, using a linear ratio-deficit bound on the low-degree sign law, we prove that every connected C₄-free graph of arbitrary order n with R_(G, k)(3) < R_(G, k)(2) satisfies e(G) ≥ 13 for c = 4, e(G) ≥ 11 for c = 5, and e(G) ≥ 10 for c = 6. Second, we improve the c = 4 bound from 14 to the exact optimum 13 by constructing two non-isomorphic 12-vertex, 13-edge connected C₄-free witnesses: G_(12, 13)^((4, a)) (|A| = 6, |B| = 6, R(2) = 13/8 > R(3) = 207/128 < R(4) = 405/248) and G_(12, 13)^((4, b)) (|A| = 7, |B| = 5, R(2) = 23/14 > R(3) = 183/112 < R(4) = 360/217), certifying global strict U-shaped unimodality on ℤ_(≥ 2) via exact shifted forward-difference polynomials Δ(u + 3) with strictly positive integer coefficients. Combining these with e_(min)(3) = 16 and the sharp tree witnesses e_(min)(c) = n_(min)(c) − 1 for all c ≥ 7, we obtain the complete closed form for e_(min)(c) and show that the minimum cyclomatic excess β₁^(min)(c) = e_(min)(c) − n_(min)(c) + 1 collapses monotonically as 3, 2, 1, 1, 0, 0, … across c = 3, 4, 5, 6, 7, ….

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| global-minimum-edge-counts-monotone-cyclomatic-reproduction-1.0.0.zip |  | `f0469d84a5eb539ad707cf28356e321eb2fd6a6161265ccd04aab2070dc3b05b` | [Zenodo](https://zenodo.org/records/25445742/files/global-minimum-edge-counts-monotone-cyclomatic-reproduction-1.0.0.zip?download=1) |
| Jung_2026_global-minimum-edge-counts-monotone-cyclomatic.pdf |  | `4c28170ceb08be2a33d6942cbd74a77240c1c91ef95a7001282c56d33b49a127` | [Zenodo](https://zenodo.org/records/25445742/files/Jung_2026_global-minimum-edge-counts-monotone-cyclomatic.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h116.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h116.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25445742](https://doi.org/10.5281/zenodo.25445742) |

## Cite

```bibtex
@misc{jung25445741,
  author = {Jung, Henry Chan},
  title = {Global Minimum Edge Counts and Monotone Cyclomatic-Excess Collapse for Non-Monotone Uniform Blow-Up Defect Ratios},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25445742}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
