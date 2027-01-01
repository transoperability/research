# Strong popularity separates fractional and modified fractional hedonic games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-19 · Preprint · 16 pages

[Version DOI: 10.5281/zenodo.25395112](https://doi.org/10.5281/zenodo.25395112) · [All versions: 10.5281/zenodo.24706082](https://doi.org/10.5281/zenodo.24706082) · [Zenodo record](https://zenodo.org/records/25395112) · [한국어](README_KO.md)

**Keywords:** hedonic games, strong popularity, Condorcet winners, coalition partitions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the strong-popularity problem studied by Matan Gilboa in Theorem 1.2 and Section 8, the unit-weight three-vertex path has a strongly popular partition only under fractional utilities, and the four-vertex paw has one only under modified fractional utilities. These sizes are minimal in their respective directions for both symmetric binary and symmetric {−1, 0, 1} weights. Directed binary weights separate the rules in both directions on three agents. Exact comparisons check six explicit matrices, and finite censuses give the minimum sizes. For modified utilities, CP-SAT reports that no grand coalition beats every bipartition with directed integer weights in [−10,000, 10,000] on four through eight agents or in [0, 10,000] on nine or ten agents. These statuses exclude blocks of the corresponding sizes and weight domains by restriction to a block. Gilboa proves completeness for Polynomial Condorcet Winner (PCW) under the fractional rule and conjectures a similar classification under the modified rule. Modified fractional PCW-hardness remains open, and a bound of three on block size for arbitrary real valuations is not established here.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| anthropos-mfhg-popularity-separation-reproduction-1.0.3.zip | 179,018 | `e6762518a79f5621d6243e175a1c423f03f3730e3cf736c914be052dcff16023` | [Zenodo](https://zenodo.org/records/25395112/files/anthropos-mfhg-popularity-separation-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_anthropos-mfhg-popularity-separation.pdf](Jung_2026_anthropos-mfhg-popularity-separation.pdf) | 153,811 | `d671a2831fd7cd1c8dfecb7d354739fc2b5949fe8f5f1745c02b2479ced99c4b` | [Zenodo](https://zenodo.org/records/25395112/files/Jung_2026_anthropos-mfhg-popularity-separation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mfhg_comparisons.py` (-ISB, -ISBO): `PASS: verify_mfhg_comparisons (6/6 exact checks, 0 floats, 0 asserts)`
- `verify_mfhg_grand_n10.py` (-ISB, -ISBO): `PASS: verify_mfhg_grand_n10 (-O immune, pure-integer): POSITIVE_CHECK(FHG K_4,K_6) + BOUNDARY_CHECK(weak MFHG K_4,K_6) O`
- `verify_mfhg_separation.py` (-ISB, -ISBO): `PASS: verify_mfhg_separation (-O immune): 6 exact witnesses, 6 exhaustive censuses, 4/4 tamper rejections, POSITIVE_CHEC`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-19 | [10.5281/zenodo.25395112](https://doi.org/10.5281/zenodo.25395112) |

## Cite

```bibtex
@misc{jung24706082,
  author = {Jung, Henry Chan},
  title = {Strong popularity separates fractional and modified fractional hedonic games},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25395112}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
