# The Gale–Berlekamp bound G137 at most 1609 and a conditional uniform bound below 1.00451

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-20 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25422050](https://doi.org/10.5281/zenodo.25422050) · [All versions: 10.5281/zenodo.24767098](https://doi.org/10.5281/zenodo.24767098) · [Zenodo record](https://zenodo.org/records/25422050) · [한국어](README_KO.md)

**Keywords:** Gale--Berlekamp switching game, Hadamard matrices, Farkas certificates, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the Gale–Berlekamp switching game studied by Brown and Spencer, the minimum over order-137 boards of the maximum switched sum is at most 1,609. Deleting three rows and three columns from a Hadamard matrix of order 140 gives quadratic budgets for integer residuals. An integer Farkas certificate excludes sums 1,611 and 1,615, and one column constraint leads to a contradiction at 1,613. Python checked the certificate and the finite comparisons in exact arithmetic; the Lean 4 kernel checked the residual cutoff and the arithmetic for the large-order estimate. Pellegrino and Raposo give a uniform normalized bound of 75√(17)/289. Assuming the earlier table bounds through order 289 outside order 137 and Hadamard existence at every positive multiple of four through 2,000, the normalized switching value is at most 1,337/121^(3/2) < 1.00451 at every positive order. Improving the order-121 upper bound and proving convergence of the normalized values to 1 remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_mathematica-berlekamp-v21.pdf |  | `0a9ca009a362cafe59821a395b0bf1467d5db21e91d8a0e742274b208d652e48` | [Zenodo](https://zenodo.org/records/25422050/files/Jung_2026_mathematica-berlekamp-v21.pdf?download=1) |
| mathematica-berlekamp-v21-reproduction-1.0.2.zip |  | `b85538f4c5962a54007d2bbfcd3842e3b0e1281ba58ca728b94217b890aa73e8` | [Zenodo](https://zenodo.org/records/25422050/files/mathematica-berlekamp-v21-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BerlekampConstant_v20.lean`: `'unified_v20_1611_137_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v21.lean`: `'BerlekampConstant_v21.dyadic_tail_lt_121' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `hadamard_helpers.py`: `compiled, no output`
- `verify_berlekamp_v21.py` (-ISB, -ISBO): `VERIFIED_OK_V21 lt_1_00451=True peak=(121,1337) n137<=1609 rhs_sum=-10022`
- `verify_dense_tail.py` (-ISB, -ISBO): `VERIFIED_OK_DENSE_TAIL H668_704_716_732=ALL_OK n713=19071 n729=19721 n701=18589 dense_290_2000_peak=(293,5037) dyadic_25`
- `verify_n137_role_separation_v2.py` (-ISB, -ISBO): `ROLE_SEP_V2_PASS checks=15 fails=0 k_1617=-5 k_1615=1 k_1613=7 k_1611=13 rhs_1611=-10022 rhs_1615=-508934 w_ge_5=37 t_gr`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-20 | [10.5281/zenodo.25422050](https://doi.org/10.5281/zenodo.25422050) |

## Cite

```bibtex
@misc{jung24767098,
  author = {Jung, Henry Chan},
  title = {The Gale–Berlekamp bound G137 at most 1609 and a conditional uniform bound below 1.00451},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25422050}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
