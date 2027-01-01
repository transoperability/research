# Centroid branch majorization and the twenty-nine-term transmission gap in trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25509572](https://doi.org/10.5281/zenodo.25509572) · [All versions: 10.5281/zenodo.25411755](https://doi.org/10.5281/zenodo.25411755) · [Zenodo record](https://zenodo.org/records/25509572)

**Keywords:** tree transmissions, hitting time asymmetry, centroid branches, weak majorization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The partial-sum conjecture of Tamura, Palacios, and Petojević holds at k = 29 for every tree order n ≥ 58: the path P_(n) maximizes the sum of the twenty-nine largest vertex transmissions minus the sum of the twenty-nine smallest, D₂₉(T) ≤ D₂₉(P_(n)). Extending the centroid branch majorization framework from k = 3, we establish the parity-split twenty-nine-vertex path lower bounds L(P_(2m)) = L(P_(2m + 1)) = 2030 (D₂₉(P_(2m)) = 29m² − 421m and D₂₉(P_(2m + 1)) = 29m² − 392m − 196), and resolve the small-order decoupling breakdown across 58 ≤ n ≤ 114 via a disjointness-coupled (d, c₁) branching-depth upper and lower bound with multi-level c₁-child refinement over r₂ ∈ {1, 2, 3, 4, 5} up to fourth-level (d₄, c_(1, 4)) splitting (worst margin −1). Using the discrete concavity of F_(k)(s) together with a prefix-pruned partition search (754,917 internal prunings, 16,892 leaves) over 58 ≤ n ≤ 165, we find 6,599 tight off-path configurations (with last tight order n = 156 and 0 for n ≥ 157): decoupled subtree DP resolves 3,786 of them, disjoint branch DP resolves 804, and the coupled (d, c₁) bound with envelope-filtered multi-level refinement up to fourth-level (d₄, c_(1, 4)) splitting resolves all 2,009 remaining cases (worst margin −1). We also prove complete path uniqueness: D₂₉(T) = D₂₉(P_(n)) if and only if T ≅ P_(n), attained at the balanced allocations (14, 15) and (15, 14) in both parities. A pure-integer Python script checks all identities, coupled bounds, 1,842 rooted trees of size 11, the pruned partition search, 1,506 three-arm spiders, and strictness controls (1,951,221 checks, 0 failures).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-hta-tti-conj-dk29-reproduction-1.0.1.zip | 99,021 | `0daab5bc587444bd0e64f33e6319075cf556ba49ed1a89408ec988244a0e8166` | [Zenodo](https://zenodo.org/records/25509572/files/mathematica-hta-tti-conj-dk29-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_mathematica-hta-tti-conj-dk29.pdf](Jung_2026_mathematica-hta-tti-conj-dk29.pdf) | 78,307 | `644760d9ce187b7ac4355ca95e0c5e9709b23aaf031c01491a8df06d57f7a275` | [Zenodo](https://zenodo.org/records/25509572/files/Jung_2026_mathematica-hta-tti-conj-dk29.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `exhaustive_search_dk29.py` (-ISB, -ISBO): `SUMMARY: checks=1951221 pruned=754917 leaves=16892 tight=6599 worst_margin=-1 rooted=1842 spiders=1506 fails=0 PASS`
- `verify_hta_dk29.py` (-ISB, -ISBO): `FAST_CERT_DK29_PASS checks=3361 neg_controls=4 ast_violations=0 d29_P58=12180 spider_margins=(-56,-1360) cert_checks=195`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509572](https://doi.org/10.5281/zenodo.25509572) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25411756](https://doi.org/10.5281/zenodo.25411756) |

## Cite

```bibtex
@misc{jung25411755,
  author = {Jung, Henry Chan},
  title = {Centroid branch majorization and the twenty-nine-term transmission gap in trees},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25509572}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
