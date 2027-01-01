# Where Do the Best Points for Spanned Lines Sit? Werman's Open Problem 8 for Lines in Every Convex Body

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-31 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25831680](https://doi.org/10.5281/zenodo.25831680) · [All versions: 10.5281/zenodo.25641029](https://doi.org/10.5281/zenodo.25641029) · [Zenodo record](https://zenodo.org/records/25831680)

**Keywords:** convex bodies, spanned lines, plank problem, Fermat-Weber functional, spherical covering, body-centered cubic lattice, B2AGI, Transoperability, Theory of Transoperability, ToT, Fermat--Weber functional

## Abstract

Werman (arXiv:2612.32629v1, 19 December 2026) studies coverings of a convex body Ω ⊂ ℝ^(d) by equal λ-neighbourhoods of the j-flats spanned by j + 1 points in Ω, and asks in Section 10, Open Problem 8, whether the minimisers M_(Ω) of the asymptotic random-covering profile lie on the boundary ∂Ω for every convex body and every j. We answer Open Problem 8 affirmatively for j = 1 (lines) in every convex body Ω ⊂ ℝ^(d) and every dimension d ≥ 2: the profile reduces on ∂Ω to a positively scaled constrained Fermat–Weber functional W(p) = ∫_(Ω)|x − p| dx, every interior point z ∈ int (Ω) satisfies the strict lower margin h(z) - h(p) ≥ 2(d-1)_d-1d || dist(z,),every minimiser is a smooth boundary point, and on polytopes minimisers lie in the relative interiors of facets (at most one per facet). The formula reproduces Werman’s Table 2 constants for unit balls in dimensions d = 2, 3, 4, 5, and recovers the square as an analytical corollary (Corollary, matching, Corollary 7.4). Open Problem 8 remains open for j ≥ 2. As two companion notes on Werman’s Open Problem 7 and Theorem 6.1(b), we record: (i) an exact brick-wall covering lemma and a conditional staggered polar-band scheme for lines in B³ (d = 3, j = 1) whose integral inequality I(0.76, 4.15) ≤ 0.239722 < 0.24 is certified in exact rational arithmetic, while the uniform-latitude arithmetic (π/p + π/(4(1 − p)) = 7π/3 at p = 3/4, not 13π/9) and the full construction-to-angle derivation for B remain pending; and (ii) a body-centered cubic (BCC) covering-radius lemma showing that, conditional on Appendix D compatibility with point-count factor (j + 2)/(j + 1) and covering-radius factor{(2k-ε)/(4k)}, the resulting constant ratio drops strictly belowe^{1/k}/{2} for every codimension k = d − j ≥ 3 (supremum < 0.908 at k = 4), with no gain for k = 2 and every j ≥ 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_where-do-best-points-spanned-lines.pdf |  | `ab8f46b18633169ffb3a992960de73bd2079bc891d6b3d00b0f987d254788a4c` | [Zenodo](https://zenodo.org/records/25831680/files/Jung_2026_where-do-best-points-spanned-lines.pdf?download=1) |
| where-do-best-points-spanned-lines-reproduction-1.0.5.zip |  | `29e66fff3ffcc06c40aa84592f50fbe6469019db62aa5099741078175c8a85d6` | [Zenodo](https://zenodo.org/records/25831680/files/where-do-best-points-spanned-lines-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `figures`, `main.tex`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_werman_planks.c` (-O0, -O3): `PASS_ALL`
- `verify_werman_planks.lean`: `'WermanPlanks.T10_bcc_k3_sharp_certificate' does not depend on any axioms`
- `verify_werman_planks.py` (-ISB, -ISBO): `PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25831680](https://doi.org/10.5281/zenodo.25831680) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25697391](https://doi.org/10.5281/zenodo.25697391) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25687908](https://doi.org/10.5281/zenodo.25687908) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25681008](https://doi.org/10.5281/zenodo.25681008) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25667329](https://doi.org/10.5281/zenodo.25667329) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25641030](https://doi.org/10.5281/zenodo.25641030) |

## Cite

```bibtex
@misc{jung25641029,
  author = {Jung, Henry Chan},
  title = {Where Do the Best Points for Spanned Lines Sit? Werman's Open Problem 8 for Lines in Every Convex Body},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25831680}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
