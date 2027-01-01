# Eightfold zCDP Tightening for Private Longitudinal Synthetic Data

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25865816](https://doi.org/10.5281/zenodo.25865816) · [All versions: 10.5281/zenodo.25865815](https://doi.org/10.5281/zenodo.25865815) · [Zenodo record](https://zenodo.org/records/25865816)

**Keywords:** differential privacy, zero-concentrated differential privacy, synthetic longitudinal data, continual release, non-adjacent form, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Negar Babashah, Anamay Chaturvedi, Monika Henzinger, and Teresa Anna Steiner (Cardinality-Preserving Continual Release of Private Synthetic Longitudinal Data, arXiv:2612.48806v1, December 2026) introduce cardinality-preserving continual differentially private mechanisms for binary and categorical longitudinal streams. Keeping their algorithms unchanged, we establish four exact analytical sharpenings. First, bounded-range zero-concentrated differential privacy (zCDP) combined with block monotonicity and the exact active level-step count reduces the zCDP budget by a factor of at least eight, cutting every error bound by at least 2√(2) universally and more when the horizon T is close to the pattern length k. Second, an explicit three-layer Hamming-weight dataset proves that the quadratic surplus bound ((+1))/(2) is sharp down to its leading constant under any deficit-only recursion, while a one-layer companion forces linear growth even with zero higher-level noise. Third, encoding invalid categorical codewords in Non-Adjacent Form (NAF) yields pointwise dominance over standard binary suffix decomposition, halves the asymptotic worst-case coefficient, and collapses the binary worst-case count from cubic to quadratic order in the bit length. Fourth, a domain-proportional adaptive union bound removes a factor of (n + 1)/2 from inside the logarithm of both binary and categorical error bounds.

Open question. Breaking quadratic surplus growth: Can a modified cardinality-preserving mechanism with O(nkT) runtime jointly regularize surplus across adjacent middle blocks to achieve O(ℓη) error instead of Θ(ℓ²η)? (Our Theorem (in the paper) rules this out only for deficit-only recursions.)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_eightfold-zcdp-tightening-private-longitudinal-synthetic.pdf](Jung_2026_eightfold-zcdp-tightening-private-longitudinal-synthetic.pdf) | 141,332 | `8775aedd09d6fc5ca590ce994fc89a2b6fc34b23c1244cec2ef241b30965a088` | [Zenodo](https://zenodo.org/records/25865816/files/Jung_2026_eightfold-zcdp-tightening-private-longitudinal-synthetic.pdf?download=1) |
| eightfold-zcdp-tightening-private-longitudinal-synthetic-reproduction-1.0.0.zip | 163,222 | `ee761981d7f0ba2a29dbc0d89ecaa1e0784b8e985fa3e2c84654c2d576c31c47` | [Zenodo](https://zenodo.org/records/25865816/files/eightfold-zcdp-tightening-private-longitudinal-synthetic-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `henzinger_2612_48806_private_longitudinal_formal.lean`, `paper`, `verify_henzinger_2612_48806_private_longitudinal.c`, `verify_henzinger_2612_48806_private_longitudinal.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `henzinger_2612_48806_private_longitudinal_formal.lean`: `'Henzinger261248806.thm_22_combined_zero_algorithm_change_gains' does not depend on any axioms`
- `verify_henzinger_2612_48806_private_longitudinal.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_henzinger_2612_48806_private_longitudinal.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25865816](https://doi.org/10.5281/zenodo.25865816) |

## Cite

```bibtex
@misc{jung25865815,
  author = {Jung, Henry Chan},
  title = {Eightfold zCDP Tightening for Private Longitudinal Synthetic Data},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25865816}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
