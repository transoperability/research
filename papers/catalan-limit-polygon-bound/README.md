# The Catalan-Constant Limit of the Tang–Wang Polygon Lower Bound for Lorentzian Matrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25791206](https://doi.org/10.5281/zenodo.25791206) · [All versions: 10.5281/zenodo.25646350](https://doi.org/10.5281/zenodo.25646350) · [Zenodo record](https://zenodo.org/records/25791206)

**Keywords:** Lorentzian matrices, bounded ratios, cut cone, clique-web facets, Catalan's constant, hyperbolic-secant random cuts, rank-two matrices, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let C_(n, r) denote the optimal bounding constant of the pure clique-web bounded ratio CW_(n)^(r) on n × n Lorentzian matrices with strictly positive entries, and let F_(n, r) = C_(n, r)^(1/(q(r + 1))) (p = q + 2r + 1, n = p + q, q ≥ 2, r ≥ 1) be its normalized constant. Tang and Wang (arXiv:2612.38194v1, Proposition 5.4) proved a regular-polygon lower bound C_(n, r) ≥ L_(p, r)^(poly). Our main result determines the exact asymptotic maximum of the normalized polygon lower bound: as r/p → α ∈ (0, 1/2), the normalized exponent converges to g(α) = (∫_(α)^(1/2)ln (2sin²(πt)) dt)/(α(1 − 2α)), which attains a unique global maximum on (0, 1/2) at α^(*) = 1/4, yielding _m → ∞ (L_4m+1,m^poly)^(1)/(2m(m+1)) = (1)/(4) e^8G/π = 2.57588424459…,where G is Catalan’s constant. Hence_{n,r} F_{n,r} ≥ {1}{4} e^{8G/π}. Moreover, every finite pair (q, r) lies strictly below this limit, so{1}{4} e^{8G/π}is the exact supremum of the normalized polygon bound; a direct scan over all 3,994,002 pairs with p ≤ 4000 (script and output in verifiers/scan_p4000.py and verifiers/scan_p4000_output.txt) agrees (closest gap 0.0012172 at p = 4000, q = 1999, r = 1000, re-checked at 50-digit precision). Along the canonical subfamily (p, q, r) = (4m + 1, 2m, m), we certify two finite witnesses:F_{13,2} ≥ ({3}{2}(1 + (π/9)))^{3/4} > 2.2277 > F_{7,1} = ^{5/4} by exact cubic Vieta cancellation, and F_(109, 18) > 2.513 by exact integer Taylor bounds. We also note the two-term convergence rate ln [(L_(4m + 1, m)^(poly))^(1/(2m(m + 1)))] = g(1/4) − (4G/π − ln 2)/m + (9g(1/4)/16 + π/96)/m² + O(1/m³). As background, we include a short self-contained re-proof of the rank ≤ 2 upper bound R_(β)(P) ≤ 2 for every normalized reduced bounded ratio—originally proved by Vaseghi (doi:10.5281/zenodo.24346395, Lemma 2.1 and Theorem 2.2)—using an infinitely divisible hyperbolic-secant square-root random variable and stating the cut-cone LP duality over t ∈ ℝ. Keywords: Lorentzian matrices, bounded ratios, cut cone, clique-web facets, Catalan’s constant, hyperbolic-secant random cuts, rank-two matrices, B2AGI, Transoperability, Theory of Transoperability, ToT.

Open question. For each fixed rank r ≥ 3 (and in particular for rank 3), is the supremum of normalized reduced bounded ratios finite as n → ∞? Tang–Wang Conjecture 1.6 and HHSW Conjecture 5.5 also remain open. Start here. For fixed rank, solve the LP of Proposition (in the paper)(1) on hyperbolic-plane configurations for n = 8, …, 12 to test whether the maximum grows with n.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| catalan-limit-polygon-bound-reproduction-1.0.3.zip |  | `973fb6c367e7b8dbe2d51536f591e786d7865726bbfc26d5309ae323cab04a33` | [Zenodo](https://zenodo.org/records/25791206/files/catalan-limit-polygon-bound-reproduction-1.0.3.zip?download=1) |
| Jung_2026_catalan-limit-polygon-bound.pdf |  | `52426b4c22dc17ce0f24820e998f1527e370913dba1b01214b8a2b51ef2d5dcf` | [Zenodo](https://zenodo.org/records/25791206/files/Jung_2026_catalan-limit-polygon-bound.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `catalan-limit-polygon-bound-1.0.0`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `lorentzian_rank2_catalan.lean`: `'LorentzianRank2Catalan.rank3_pentagram_violates_bound2' does not depend on any axioms`
- `verify_lorentzian_rank2_catalan_c99.c` (-O0, -O3): `OUTPUT_DIGEST_64=d3d1d467c42a7f78`
- `scan_p4000.py` (-ISB, -ISBO): `SCAN_VERIFICATION=PASS`
- `verify_lorentzian_rank2_catalan.py` (-ISB, -ISBO): `OUTPUT_DIGEST_64=d3d1d467c42a7f78`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25791206](https://doi.org/10.5281/zenodo.25791206) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25762270](https://doi.org/10.5281/zenodo.25762270) |
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25720348](https://doi.org/10.5281/zenodo.25720348) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25646351](https://doi.org/10.5281/zenodo.25646351) |

## Cite

```bibtex
@misc{jung25646350,
  author = {Jung, Henry Chan},
  title = {The Catalan-Constant Limit of the Tang–Wang Polygon Lower Bound for Lorentzian Matrices},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25791206}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
