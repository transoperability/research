# Step-Up Breakdown Frontier and Extended Half-Slope Law for Blow-Up Defect Ratios

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25509107](https://doi.org/10.5281/zenodo.25509107) · [All versions: 10.5281/zenodo.25463835](https://doi.org/10.5281/zenodo.25463835) · [Zenodo record](https://zenodo.org/records/25509107)

**Keywords:** blow-up defect ratios, forward differences, complete monotonicity, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers d ≥ 2 and a ≥ 2, let W(d, a) = C(d + a − 1, a) − d, f_(d, c)(a) = W(d, a)/W(c, a), g_(c)(a) = W(c + 1, a)/W(c, a), and h_(c)(a) = (a − 1)/W(c, a). Earlier exact-rational work established that the alternating m-th forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) is strictly positive for all c ≥ k + 2 when m ∈ {3, 4, 5}, fails on finite contiguous c-windows starting at m = 6 with maximal failing gaps k_(max)(6) = 2 and k_(max)(7) = 4, and obeys k_(max)(m) ≥ 5 for m ∈ {8, 9}. This raised the conjecture that the breakdown frontier follows the linear law k_(max)(m) = 2(m − 5). Using exact rational arithmetic over 6 ≤ m ≤ 15, we refute this conjecture: while k_(max)(m) = 2m − 10 holds for 6 ≤ m ≤ 9 (values 2, 4, 6, 8), the intercept jumps upward by +1 at m = 10 to give k_(max)(m) = 2m − 9 for 10 ≤ m ≤ 15 (values 11, 13, 15, 17, 19, 21). The minimal counterexample is (m, k) = (10, 11), which fails on the contiguous window c ∈ {21, 22, 23} and achieves the exact finite-c threshold α_(10, max)(11) ∈ (900/10000,901/10000) < 1/11 uniquely at c = 22 over 13 ≤ c ≤ 45. Finally, we extend the minimal complete-monotonicity failure order m^(*)(c) of h_(c) at a = 2 from c = 28 to c = 70, confirming m^(*)(c) = ⌊c/2⌋ + 5 without exception across all 51 consecutive integers 20 ≤ c ≤ 70.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| step-up-breakdown-frontier-extended-half-reproduction-1.0.1.zip |  | `008540658d3444e9a8dc27fbb0f36f704d76972986f7570ddaa3fb752194e211` | [Zenodo](https://zenodo.org/records/25509107/files/step-up-breakdown-frontier-extended-half-reproduction-1.0.1.zip?download=1) |
| Jung_2026_step-up-breakdown-frontier-extended-half.pdf |  | `835b7c9bb5ed265f8c7dad20491d2796d8dc6cb00fcf3a9123d00d628110dddf` | [Zenodo](https://zenodo.org/records/25509107/files/Jung_2026_step-up-breakdown-frontier-extended-half.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h133.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h133.py` (-ISB, -ISBO): `SUMMARY: 8/8 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509107](https://doi.org/10.5281/zenodo.25509107) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25463836](https://doi.org/10.5281/zenodo.25463836) |

## Cite

```bibtex
@misc{jung25463835,
  author = {Jung, Henry Chan},
  title = {Step-Up Breakdown Frontier and Extended Half-Slope Law for Blow-Up Defect Ratios},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25509107}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
