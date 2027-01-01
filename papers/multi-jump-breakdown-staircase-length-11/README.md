# The Multi-Jump Breakdown Staircase, Length-11 Trigger, and Full Half-Slope Verification for Blow-Up Defect Ratios

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25484432](https://doi.org/10.5281/zenodo.25484432) · [All versions: 10.5281/zenodo.25464255](https://doi.org/10.5281/zenodo.25464255) · [Zenodo record](https://zenodo.org/records/25484432)

**Keywords:** blow-up defect ratios, forward differences, complete monotonicity, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers d ≥ 2 and a ≥ 2, let W(d, a) = C(d + a − 1, a) − d, f_(d, c)(a) = W(d, a)/W(c, a), g_(c)(a) = W(c + 1, a)/W(c, a), and h_(c)(a) = (a − 1)/W(c, a). Earlier exact-rational work refuted the naive linear frontier k_(max)(m) = 2(m − 5) for non-positivity of (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) at m = 10, where k_(max)(m) jumped from 2m − 10 (6 ≤ m ≤ 9) to 2m − 9 (10 ≤ m ≤ 15). Extending the exact rational computation to 6 ≤ m ≤ 26, we uncover a repeating multi-jump staircase: k_(max)(m) jumps by +1 relative to 2m − 10 at m = 10, m = 17, and m = 25, giving four exact plateaus 2m − 10 (6 ≤ m ≤ 9), 2m − 9 (10 ≤ m ≤ 16), 2m − 8 (17 ≤ m ≤ 24), and 2m − 7 (25 ≤ m ≤ 26). Remarkably, all three transitions obey the identical sawtooth trigger: the top negative c-window reaches exact length 11 immediately before each jump (m ∈ {9, 16, 24}), resets to exact length 3 on the jump order (m ∈ {10, 17, 25}), and stays strictly below 11 everywhere else on 6 ≤ m ≤ 26. Finally, we give a full all-order exact-rational verification (checking every 0 ≤ m < m^(*)(c)) that the minimal complete-monotonicity failure order m^(*)(c) of h_(c) at a = 2 equals ⌊c/2⌋ + 5 without exception across all 81 consecutive integers 20 ≤ c ≤ 100.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multi-jump-breakdown-staircase-length-11-reproduction-1.0.1.zip | 341,181 | `06244b6fb84330f197d33af1731bd3b0ea23b870f0289c9ec0f34b2584d282e4` | [Zenodo](https://zenodo.org/records/25484432/files/multi-jump-breakdown-staircase-length-11-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_multi-jump-breakdown-staircase-length-11.pdf](Jung_2026_multi-jump-breakdown-staircase-length-11.pdf) | 214,499 | `c219004afbaffa8491397e8e593be99361a36f3a5ddc8528b9451588d1dcd80c` | [Zenodo](https://zenodo.org/records/25484432/files/Jung_2026_multi-jump-breakdown-staircase-length-11.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h134.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h134.py` (-ISB, -ISBO): `SUMMARY: 6/6 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25484432](https://doi.org/10.5281/zenodo.25484432) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25464256](https://doi.org/10.5281/zenodo.25464256) |

## Cite

```bibtex
@misc{jung25464255,
  author = {Jung, Henry Chan},
  title = {The Multi-Jump Breakdown Staircase, Length-11 Trigger, and Full Half-Slope Verification for Blow-Up Defect Ratios},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25484432}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
