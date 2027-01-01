# Welfare below 0.793291 for seller-offering with arbitrary price caps

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25229885](https://doi.org/10.5281/zenodo.25229885) · [All versions: 10.5281/zenodo.24791835](https://doi.org/10.5281/zenodo.24791835) · [Zenodo record](https://zenodo.org/records/25229885)

**Keywords:** bilateral trade, seller-offering, price caps, social welfare, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A price cap between two buyer values can outperform every cap at a buyer value. We illustrate this using a two-by-two example and bound the best cap on a rational instance with 42 buyer values and 41 seller costs. Under the convention of staying out at zero profit, even welfare-maximizing positive-profit ties give less than 0.793291 of optimal welfare. Two rational checkers cover support points, ties, entry thresholds and the intervals between them.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_seller-price-caps.pdf](Jung_2026_seller-price-caps.pdf) | 122,619 | `240dadd84b86e8be3cf4090c71bd3b903b0c7a29252362a02a8a892714eb2bee` | [Zenodo](https://zenodo.org/records/25229885/files/Jung_2026_seller-price-caps.pdf?download=1) |
| seller-price-caps-reproduction-1.0.3.zip | 141,365 | `e07707b06c0cf13a70513ba3bcf302c6fa914422023947ebbb4d40392f3627f9` | [Zenodo](https://zenodo.org/records/25229885/files/seller-price-caps-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `DISCOVERY.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SellerOfferingCap.lean`: `'SellerOfferingCap.sep_below_rho_star' does not depend on any axioms`
- `verify_seller_cap_20261203.py` (-ISB, -ISBO): `VERIFIED_SELLER_CAP checks=14 fails=0 n40_ub_num=58096887662673433531601510282739934284447380851301765719306128654683136`
- `verify_gap_structure_and_small_example.py` (-ISB, -ISBO): `GAP_STRUCTURE_PASS ex_2x2_r1=14/17 ex_2x2_r3=15/17 ex_2x2_rgap=1 gaps=41 bps=860 pos_bps=820 zero_bps=40 mids=901 probes`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25229885](https://doi.org/10.5281/zenodo.25229885) |

## Cite

```bibtex
@misc{jung24791835,
  author = {Jung, Henry Chan},
  title = {Welfare below 0.793291 for seller-offering with arbitrary price caps},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25229885}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
