# Polynomial-Time 1/84-Maximin Share Allocations for Subadditive Valuations

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25649351](https://doi.org/10.5281/zenodo.25649351) · [All versions: 10.5281/zenodo.25579389](https://doi.org/10.5281/zenodo.25579389) · [Zenodo record](https://zenodo.org/records/25649351)

**Keywords:** maximin share, subadditive valuations, fair division, set splitting, martingale concentration, configuration LP, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Following Feige and Fine’s first constant-factor existence bound ((1)/(8)-MMS, arXiv:2612.31277v1), Neogi, Pashkovich, and Swamy (arXiv:2612.35816v1) proved (1)/(9)-MMS existence and gave the first polynomial-time constant-factor algorithm for subadditive valuations—a randomized (1)/(271)-MMS algorithm in the value-and-demand oracle model—while explicitly noting that they did not optimize the algorithmic constant. By tightening three components of their polynomial-time framework (a β-generalized lower-envelope (μ)/(2)-v_max set-splitting lemma, an unbalanced item partition analyzed via a self-contained martingale proof of the Frankl–Tokushige q-wise p-biased concentration bound, and an LP-scaling singleton bound), we improve the expected polynomial-time guarantee to (1)/(84)-MMS for every n ≥ 1 (with a unified (1)/(85)-MMS branch for all n ≥ 2 and asymptotic limit (1)/(80)). We also give an elementary tightness example for the (1)/(2) factor in the mirroring-bid step.

Open question. Best polynomial-time constant: What is the largest constant ρ for which a ρ-MMS allocation for subadditive valuations can be computed in (expected or deterministic) polynomial time with value and demand oracles, and in particular can one beat the (1)/(80) asymptotic floor of the present two-phase pipeline?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_subadditive-mms-84-2026.pdf](Jung_2026_subadditive-mms-84-2026.pdf) | 183,226 | `7e8fa21c7696858f04b438ae84f05634206f5f036584c6811432f9023e257929` | [Zenodo](https://zenodo.org/records/25649351/files/Jung_2026_subadditive-mms-84-2026.pdf?download=1) |
| subadditive-mms-84-2026-reproduction-1.0.2.zip | 209,194 | `2ea962f4dfb2061e9c2658d08cc39116686d648c43cec933b9597fc3dfbcb34c` | [Zenodo](https://zenodo.org/records/25649351/files/subadditive-mms-84-2026-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_subadditive_mms_84.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_subadditive_mms_84.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25649351](https://doi.org/10.5281/zenodo.25649351) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25579943](https://doi.org/10.5281/zenodo.25579943) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579390](https://doi.org/10.5281/zenodo.25579390) |

## Cite

```bibtex
@misc{jung25579389,
  author = {Jung, Henry Chan},
  title = {Polynomial-Time 1/84-Maximin Share Allocations for Subadditive Valuations},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25649351}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
