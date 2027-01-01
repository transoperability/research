# Complete Closed-Form Determination of n_min(c) for All c >= 3: n_min(c) = 4 + ceil(sqrt(c + 4)) for Every Integer c >= 33

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25447687](https://doi.org/10.5281/zenodo.25447687) · [All versions: 10.5281/zenodo.25447686](https://doi.org/10.5281/zenodo.25447686) · [Zenodo record](https://zenodo.org/records/25447687)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, $C_4$-free graphs, uniform blow-ups, defect ratio unimodality, pair-packing bound, closed-form extremal order

## Abstract

We determine the exact minimum base order n_(min)(c) of connected C₄-free graphs whose uniform blow-up weight assignment k ∈ {1, c}^(V) yields a globally strictly U-shaped defect ratio R(a) on ℤ_(≥ 2) with unique minimum â = 3 for every integer c ≥ 3. Combining the exact ratio identity g_d(a):= W(d+1,a)/W(d,a) = 1 + (a)/(d) + (a-1)/(W(d,a)) with exact star-tree boundary identities and the C₄-free pair-packing bound, we prove that for every integer m ≥ 8 and every integer c in the quadratic block (m − 2)² − 3 ≤ c ≤ (m − 1)² − 4, the minimum order is exactly n_(min)(c) = m + 3, attained by the (m + 3)-vertex, (m + 2)-edge star-tree T_(m + 3, m)^((c)). Since these blocks partition ℤ_(≥ 33) with zero gaps, we obtain the exact closed-form law n_min(c) = 4 + √(c + 4) for every integer c ≥ 33 (together with n_(min)(32) = 11 and the complete earlier table for 3 ≤ c ≤ 31). In particular, _c → ∞ n_min(c)/√(c) = 1, settling the asymptotic growth rate question from earlier papers in this series with exact leading constant.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| complete-closed-form-determination-n-min-reproduction-1.0.0.zip |  | `fb7c914baad231afdfa4984d1b78e3e5d2b3b36de443cd1b8c699f3180e8808e` | [Zenodo](https://zenodo.org/records/25447687/files/complete-closed-form-determination-n-min-reproduction-1.0.0.zip?download=1) |
| Jung_2026_complete-closed-form-determination-n-min.pdf |  | `7891b23730643bd4b44a85668fdc228a8a5b74b221282c31423bf8ddc3530a8c` | [Zenodo](https://zenodo.org/records/25447687/files/Jung_2026_complete-closed-form-determination-n-min.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h115.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h115.py` (-ISB, -ISBO): `CLOSED_FORM_ALL_C_GE_33=4+ceil(sqrt(c+4)) N_MIN_32=11 N_MIN_33_45=11 N_MIN_46_60=12 N_MIN_61_77=13 N_MIN_78_96=14 T11_8_`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25447687](https://doi.org/10.5281/zenodo.25447687) |

## Cite

```bibtex
@misc{jung25447686,
  author = {Jung, Henry Chan},
  title = {Complete Closed-Form Determination of n_min(c) for All c >= 3: n_min(c) = 4 + ceil(sqrt(c + 4)) for Every Integer c >= 33},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25447687}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
