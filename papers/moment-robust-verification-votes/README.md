# Eleven votes beat forty-five under moment uncertainty

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-14 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25173461](https://doi.org/10.5281/zenodo.25173461) · [All versions: 10.5281/zenodo.25072697](https://doi.org/10.5281/zenodo.25072697) · [Zenodo record](https://zenodo.org/records/25173461)

**Keywords:** moment uncertainty, minimax optimization, majority voting, Bernstein polynomials, two-point distributions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

With a fixed budget of 320 units, how many verification votes should be spent on each candidate? Under a Beta(1,4) error law the optimal schedule uses 45 votes. When only the mean and variance are fixed at 1/5 and 2/75, the unique minimax choice is 11 votes for each of 85 candidates. A rational polynomial majorant, feasible two-point laws and a coupling argument certify the choice across all 638 feasible odd vote counts. The worst-case accuracy lies between 46.0839% and 46.0899% in this independent-candidate model.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| moment-robust-verification-votes-reproduction-1.0.1.zip | 122,683 | `ac03ba7a76ac8f647a8951b3e9551609922ed2829cb39803be499f381c972fa1` | [Zenodo](https://zenodo.org/records/25173461/files/moment-robust-verification-votes-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_moment-robust-verification-votes.pdf](Jung_2026_moment-robust-verification-votes.pdf) | 113,096 | `7c88e8a9398585d70627205bb8589bd6faca16431988aa4714c87d3e0ab3965b` | [Zenodo](https://zenodo.org/records/25173461/files/Jung_2026_moment-robust-verification-votes.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VOTE_BUDGET_PASS feasible=638 parametric=4 minimax_votes=11 candidates=85 bernstein=3072 ast=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-14 | [10.5281/zenodo.25173461](https://doi.org/10.5281/zenodo.25173461) |

## Cite

```bibtex
@misc{jung25072697,
  author = {Jung, Henry Chan},
  title = {Eleven votes beat forty-five under moment uncertainty},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25173461}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
