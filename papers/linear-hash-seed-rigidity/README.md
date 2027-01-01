# Equality in the minimum-size bound for linear universal hashing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25226311](https://doi.org/10.5281/zenodo.25226311) · [All versions: 10.5281/zenodo.24864396](https://doi.org/10.5281/zenodo.24864396) · [Zenodo record](https://zenodo.org/records/25226311) · [한국어](README_KO.md)

**Keywords:** universal hashing, partial spreads, rank-metric codes, MRD codes, finite fields, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When does the minimum number of linear hash maps force the directions with no collisions to form a subspace? Over any finite field this is forced as soon as the input dimension is at least twice the output dimension. Below that threshold, replacing one kernel produces an optimal family without this property. Above and at the threshold, the classification is equivalent in fixed coordinates to maximum rank distance codes, including a non-additive example over the field of three elements.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_linear-hash-seed-rigidity.pdf](Jung_2026_linear-hash-seed-rigidity.pdf) | 126,546 | `f811f1283317cbf943db19b329feb6ad2adc1268362bef343ba9b2c68c4e3b7a` | [Zenodo](https://zenodo.org/records/25226311/files/Jung_2026_linear-hash-seed-rigidity.pdf?download=1) |
| linear-hash-seed-rigidity-reproduction-1.0.2.zip | 141,827 | `5825468c46d14335ed61962ed560625a14b649b69a95a1104a5080477b66204f` | [Zenodo](https://zenodo.org/records/25226311/files/linear-hash-seed-rigidity-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `DISCOVERY.md`, `GIANTS.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `PASS six dimensions, including both sides of n=2m`
- `verify_general_field_and_mrd.py` (-ISB, -ISBO): `LINEAR_HASH_GENERAL_VERIFIED fp_cases=5 swap_nonsubspace=4 hall_f3_mrd=9/9 hall_nonadditive_shifts=9/9 negative_checks=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25226311](https://doi.org/10.5281/zenodo.25226311) |

## Cite

```bibtex
@misc{jung24864396,
  author = {Jung, Henry Chan},
  title = {Equality in the minimum-size bound for linear universal hashing},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25226311}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
