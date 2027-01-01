# Word-boundary conditioning and dispersion in speech information rates

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-02 · Preprint · 16 pages

[Version DOI: 10.5281/zenodo.25876624](https://doi.org/10.5281/zenodo.25876624) · [All versions: 10.5281/zenodo.24730599](https://doi.org/10.5281/zenodo.24730599) · [Zenodo record](https://zenodo.org/records/25876624) · [한국어](README_KO.md)

**Keywords:** speech information rate, conditional entropy, word boundaries, coefficient of variation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Coupé, Oh, Dediu, and Pellegrino’s word-boundary reset gives a conditional entropy of 1/2 bit per symbol on the cycle 01 10 01 10, compared with 1 bit given the preceding symbol and 0 bits given both the preceding symbol and the boundary flag. A mutual-information decomposition separates the information lost by withholding the preceding symbol at word onsets from the information gained by revealing the boundary flag, proving upper and lower bounds on their difference, attained in the balanced binary case. The cycle 01 10 01 10 attains the balanced-onset binary lower bound −1/2, whereas the equal-length cycle 00 01 11 10 reverses the sign to (3)/(4)log_2 3 - 1 ≈ +0.1887 bits. Applying this mechanism to real language data is bounded by five structural gaps: unit and alphabet granularity, missing cross-word sequences in frequency dictionaries, the absence of a noiseless acoustic boundary flag, higher-order context and finite-sample bias, and the separation between mean entropy shifts and cross-language dispersion. Across Coupé et al.’s 2,288 supplementary observations, pooled dispersion falls from 0.1731 to 0.1302, but rises from 0.1172 to 0.1277 in the seven dictionary-based languages and from 0.1570 to 0.1637 in the three MULTEXT languages.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| lingua-info-rate-symmetry-reproduction-1.0.4.zip | 198,804 | `c5da03c09cb0718f8be4b6764a5adb45ee80b7523a20124e517bf26a6f1a8ad6` | [Zenodo](https://zenodo.org/records/25876624/files/lingua-info-rate-symmetry-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_lingua-info-rate-symmetry.pdf](Jung_2026_lingua-info-rate-symmetry.pdf) | 134,644 | `1dd99b026aa65f53f56d4e96151726caa4f2b0697903c4f0de045fec4966999f` | [Zenodo](https://zenodo.org/records/25876624/files/Jung_2026_lingua-info-rate-symmetry.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `inputs`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `LinguaInfoRateSymmetry.lean`: `'LinguaInfoRateSymmetry.cv_sq_contraction_with_positive_covariance' does not depend on any axioms`
- `replay_udhr.py` (-ISB, -ISBO): `}`
- `verify_boundary_reset_limits.py` (-ISB, -ISBO): `BOUNDARY_LIMITS_VERIFIED_OK cycles=336 regimes=(neg=254,zero=28,pos=54) balanced_min=-0.5000 pos2_diff=+0.1887 dict_rows`
- `verify_lingua_ir.py` (-ISB, -ISBO): `VERIFIED_OK preseal=b4b9aecbbd16 rows=2288 r_ID_dW=-0.5097 fd_cv=0.1172->0.1277 rt_cv=0.1920->0.1273 dyadic=(0.0<0.5<1.0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-02 | [10.5281/zenodo.25876624](https://doi.org/10.5281/zenodo.25876624) |
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25867015](https://doi.org/10.5281/zenodo.25867015) |
| 1.0.2 | 2026-12-20 | [10.5281/zenodo.25421432](https://doi.org/10.5281/zenodo.25421432) |

## Cite

```bibtex
@misc{jung24730599,
  author = {Jung, Henry Chan},
  title = {Word-boundary conditioning and dispersion in speech information rates},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876624}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
