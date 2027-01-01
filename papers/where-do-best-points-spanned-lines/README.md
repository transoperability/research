# Where Do the Best Points for Spanned Lines Sit? Werman's Open Problem 8 for Lines in Every Convex Body

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25641030](https://doi.org/10.5281/zenodo.25641030) · [All versions: 10.5281/zenodo.25641029](https://doi.org/10.5281/zenodo.25641029) · [Zenodo record](https://zenodo.org/records/25641030)

**Keywords:** convex bodies, spanned lines, plank problem, Fermat-Weber functional, spherical covering, body-centered cubic lattice, B2AGI, Transoperability, Theory of Transoperability, ToT, Fermat--Weber functional

## Abstract

Werman (arXiv:2612.32629v1, 19 December 2026) studies coverings of a convex body Ω ⊂ ℝ^(d) by equal λ-neighbourhoods of the j-flats spanned by j + 1 points in Ω, and asks in Section 10, Open Problem 8, whether the minimisers M_(Ω) of the asymptotic random-covering profile lie on the boundary ∂Ω for every convex body and every j. We answer Open Problem 8 affirmatively for j = 1 (lines) in every convex body Ω ⊂ ℝ^(d) and every dimension d ≥ 2: the profile reduces on ∂Ω to a positively scaled constrained Fermat–Weber functional W(p) = ∫_(Ω)|x − p| dx, every interior point z ∈ int (Ω) satisfies the strict lower margin h(z) - h(p) ≥ 2(d-1)_d-1d || dist(z,),every minimiser is a smooth boundary point, and on polytopes minimisers lie in the relative interiors of facets (at most one per facet). The formula reproduces Werman’s Table 2 constants for unit balls in every dimension and the square (Corollary 7.4). Open Problem 8 remains open for j ≥ 2. As two companion results on Werman’s Open Problem 7 and Theorem 6.1(b), we prove that for lines in the three-dimensional ball (d = 3, j = 1), staggered polar-band clusters yield limsup_(n → ∞)n λ_(B³)⁽¹⁾(n) ≤ 13π/9 ≈ 4.538 with uniform latitudes and ≤ 4.1415 with variable latitudes (certified at 4.15, less than half of Werman’s6{2} ≈ 8.485), and that inserting a body-centered cubic (BCC) lattice into Werman’s Appendix D construction lowers the general upper-bound constant U_(d, j) for every codimension k = d − j ≥ 3 by a factor strictly less thane^{1/k}/{2} (worst-case supremum < 0.908 at k = 4), with no gain for k = 2 and every j ≥ 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| where-do-best-points-spanned-lines-reproduction-1.0.0.zip | 280,327 | `239cf67ec988750e47600f26610442e66d2e99116a765e0ec4a26d29df74de11` | [Zenodo](https://zenodo.org/records/25641030/files/where-do-best-points-spanned-lines-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_where-do-best-points-spanned-lines.pdf](Jung_2026_where-do-best-points-spanned-lines.pdf) | 213,910 | `c34836976356889320a4b3a362a9badfad48c665992c549f1a472349ae9e899c` | [Zenodo](https://zenodo.org/records/25641030/files/Jung_2026_where-do-best-points-spanned-lines.pdf?download=1) |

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
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25641030](https://doi.org/10.5281/zenodo.25641030) |

## Cite

```bibtex
@misc{jung25641029,
  author = {Jung, Henry Chan},
  title = {Where Do the Best Points for Spanned Lines Sit? Werman's Open Problem 8 for Lines in Every Convex Body},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25641030}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
