# Centroid branch majorization and the thirty-term transmission gap in trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25552835](https://doi.org/10.5281/zenodo.25552835) · [All versions: 10.5281/zenodo.25412531](https://doi.org/10.5281/zenodo.25412531) · [Zenodo record](https://zenodo.org/records/25552835)

**Keywords:** tree transmissions, hitting time asymmetry, centroid branches, weak majorization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The partial-sum conjecture of Tamura, Palacios, and Petojević holds at k = 30 for every tree order 60 ≤ n ≤ 175: the path P_(n) maximizes the sum of the thirty largest vertex transmissions minus the sum of the thirty smallest, D₃₀(T) ≤ D₃₀(P_(n)). (The extension of Case 2 to n ≥ 176 remains open pending an analytic large-n bound.) Extending the centroid branch majorization framework from k = 3, we establish the parity-split thirty-vertex path lower bounds L(P_(2m)) = 2240 and L(P_(2m + 1)) = 2255 (D₃₀(P_(2m)) = 30m² − 450m and D₃₀(P_(2m + 1)) = 30m² − 420m − 225), and resolve the small-order decoupling breakdown across 60 ≤ n ≤ 121 via a disjointness-coupled (d, c₁) branching-depth upper and lower bound with exact knapsack upper-envelope handling for r₂ > c₁ and multi-level c₁-child refinement over r₂ ∈ {1, 2, 3, 4, 5} up to fourth-level (d₄, c_(1, 4)) splitting (worst margin −1). Using the discrete concavity of F_(k)(s) together with a prefix-pruned partition search (900,063 internal prunings, 20,320 leaves) over 60 ≤ n ≤ 175, we find 8,645 tight off-path configurations (last tight order n = 167, none for 168 ≤ n ≤ 175): decoupled subtree DP resolves 4,798, disjoint branch DP resolves 1,029, and the coupled (d, c₁) bound with exact knapsack handling and envelope-filtered multi-level refinement up to fourth-level (d₄, c_(1, 4)) splitting resolves all 2,818 remaining cases (worst margin −1). We also prove complete path uniqueness within 60 ≤ n ≤ 175: D₃₀(T) = D₃₀(P_(n)) if and only if T ≅ P_(n), attained uniquely at the balanced allocation (15, 15) in both parities. A pure-integer Python script checks all identities, coupled bounds, 1,842 rooted trees of size 11 at n = 60, the pruned partition search, 1,762 tight three-branch configurations, and strictness controls (4,388,520 checks, 0 failures).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-hta-tti-conj-dk30-reproduction-1.0.2.zip |  | `016dcacfedeb85c352a70d27d84238dc62c4385c71dfbac34674b54d0233b0c1` | [Zenodo](https://zenodo.org/records/25552835/files/mathematica-hta-tti-conj-dk30-reproduction-1.0.2.zip?download=1) |
| Jung_2026_mathematica-hta-tti-conj-dk30.pdf |  | `eda6cf2a4e6ab0d63e1c409a599de7c29289fcb36951f569493a343e4c02ace2` | [Zenodo](https://zenodo.org/records/25552835/files/Jung_2026_mathematica-hta-tti-conj-dk30.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `exhaustive_search_dk30.py` (-ISB, -ISBO): `SUMMARY: checks=4388520 pruned=900063 leaves=20320 tight=8645 worst_margin=-1 rooted=1842 spiders=1762 fails=0 PASS`
- `verify_hta_dk30.py` (-ISB, -ISBO): `FAST_CERT_DK30_PASS checks=3723 neg_controls=4 ast_violations=0 d30_P60=13500 spider_margins=(-60,-1500,-86,-165) cert_c`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552835](https://doi.org/10.5281/zenodo.25552835) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25515157](https://doi.org/10.5281/zenodo.25515157) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25412532](https://doi.org/10.5281/zenodo.25412532) |

## Cite

```bibtex
@misc{jung25412531,
  author = {Jung, Henry Chan},
  title = {Centroid branch majorization and the thirty-term transmission gap in trees},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25552835}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
