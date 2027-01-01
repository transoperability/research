# Exact subsidy bounds and separation witnesses for market-valued fair division

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25837042](https://doi.org/10.5281/zenodo.25837042) · [All versions: 10.5281/zenodo.25828857](https://doi.org/10.5281/zenodo.25828857) · [Zenodo record](https://zenodo.org/records/25837042)

**Keywords:** fair division, subsidies, proportionality, market values, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the four unnumbered open questions in Section 8 of Ranjan, Sanpui, and Nimbhorkar (arXiv:2612.47109v1 [cs.GT; cs.DS; cs.MA], December 29, 2026, scheduled for AAMAS 2027), referred to here as Questions 1–4 (Question 2 on constant-c sEFc+sEF-able existence remains open). First (Question 3), an adjacent-step argument lowers the quadratic subjective term of Proposition 21 for Algorithm 2 from (n − 1)²δ to (n(n-1))/(2)δ (equal at n = 2, strictly smaller for n ≥ 3, separating dummy-removal (n − 1)b and market EF1 (n − 1)c_(max)); while (n(n-1))/(2)δ is already known for general EF1 allocations via Kawase et al. (2025a), our contribution is an explicit (n − 1)-round bivalued family proving Algorithm 2 attains (n(n-1))/(2)δ exactly for every n ≥ 2 under both standard Kahn and decreasing-p_(i) tie-breaking (ties by increasing index). Second (Question 4, n = 2), LP vertex counting and whole-instance agent relabeling reduce every 2-agent instance to at most two fractional goods with α + β ≤ 1, where a 3-point negative coupling proves total expected sPROP subsidy ≤ (1)/(4)+(1)/(4)+(1)/(2)=1=n/2, matching the complete-allocation lower bound. Third (Question 4, general n), independent rounding gives (√(4n^2-2n))/(2)<n (strictly beating Theorem 31’s (5n − 4)/4 for all n ≥ 3 and extending to (d)/(2)√(n(dn-1)/2) in d-dimensional MDSFD), with universal complete-allocation lower bound ≥ n/2 (even n) and ≥ (n² − 1)/(2n) (odd n). Fourth (Question 1), we refute personalized-3-valued sEF1+sEF-able at n = 3, m = 4, c = (2, 2, 2, 1) via a global-5-valued witness and a second witness of maximum integer value 10; whether global-3-valued valuations always admit an sEF1+sEF-able allocation remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-subsidy-bounds-separation-witnesses-market.pdf |  | `b0cde699570946451c6591a7e47107715b432a452413d82b1fdc12d2e3622dc5` | [Zenodo](https://zenodo.org/records/25837042/files/Jung_2026_exact-subsidy-bounds-separation-witnesses-market.pdf?download=1) |
| exact-subsidy-bounds-separation-witnesses-market-reproduction-1.0.1.zip |  | `44da79dc202ee7eae201d2163053f82806434a38a59eae996e7f280d7ee1be11` | [Zenodo](https://zenodo.org/records/25837042/files/exact-subsidy-bounds-separation-witnesses-market-reproduction-1.0.1.zip?download=1) |

## Machine check before release

- `verify_sfdm_2612_47109.py` (-ISB, -ISBO): `SFDM_2612_47109_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25837042](https://doi.org/10.5281/zenodo.25837042) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828858](https://doi.org/10.5281/zenodo.25828858) |

## Cite

```bibtex
@misc{jung25828857,
  author = {Jung, Henry Chan},
  title = {Exact subsidy bounds and separation witnesses for market-valued fair division},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25837042}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
