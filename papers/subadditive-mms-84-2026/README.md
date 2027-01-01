# Polynomial-Time 1/84-Maximin Share Allocations for Subadditive Valuations

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25729125](https://doi.org/10.5281/zenodo.25729125) · [All versions: 10.5281/zenodo.25579389](https://doi.org/10.5281/zenodo.25579389) · [Zenodo record](https://zenodo.org/records/25729125)

**Keywords:** maximin share, subadditive valuations, fair division, set splitting, martingale concentration, configuration LP, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Following Feige and Fine (arXiv:2612.31277v1), who established the first constant-factor existence bound ((1)/(8)-MMS), Neogi, Pashkovich, and Swamy (arXiv:2612.35816v1) proved (1)/(9)-MMS existence and gave the first polynomial-time constant-factor algorithm for subadditive valuations—a randomized (1)/(271)-MMS algorithm stated with demand-oracle access—while explicitly noting that they did not optimize the algorithmic constant. By tightening three components of their polynomial-time framework (a β-generalized lower-envelope (μ)/(2)-v_max set-splitting lemma, an unbalanced item partition analyzed via a self-contained martingale proof of the Frankl–Tokushige q-wise p-biased concentration bound, and an LP-scaling singleton bound), we obtain an expected polynomial-time (1)/(84)-MMS guarantee in the value-and-demand oracle model for every n ≥ 1 (with a unified (1)/(85)-MMS branch for all n ≥ 2 and an exact-rational residual guarantee 1/R̄(n₁) tending to (1)/(80) as the number n₁ of agents remaining after singleton preprocessing grows, surpassing (1)/(84) for all n₁ ≥ 36, (1)/(83) for all n₁ ≥ 51, and (1)/(82) for all n₁ ≥ 81). Under a bounded encoding length σ of the valuation values, the value queries can be simulated by demand queries via Blumrosen–Nisan, so the same guarantees hold with demand-oracle access alone in expected poly (n, m, σ) time. We also give an elementary tightness example for the (1)/(2) factor in the mirroring-bid step.

Open question. Best polynomial-time constant: What is the largest constant ρ for which a ρ-MMS allocation for subadditive valuations can be computed in (expected or deterministic) polynomial time with value and demand oracles, and in particular can one beat the (1)/(80) large-residual-instance limit of the present two-phase pipeline?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_subadditive-mms-84-2026.pdf |  | `ef4d73dd30ab5276d84075d1de2dd9ee3768dc7c36a9a303723259928ec57e08` | [Zenodo](https://zenodo.org/records/25729125/files/Jung_2026_subadditive-mms-84-2026.pdf?download=1) |
| subadditive-mms-84-2026-reproduction-1.0.6.zip |  | `2cd9b4b18ad348340ddcc8afd332455a0d0593e369e144d0631694acea50a0a6` | [Zenodo](https://zenodo.org/records/25729125/files/subadditive-mms-84-2026-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_subadditive_mms_84.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_subadditive_mms_84.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25729125](https://doi.org/10.5281/zenodo.25729125) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25724397](https://doi.org/10.5281/zenodo.25724397) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25679875](https://doi.org/10.5281/zenodo.25679875) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25672807](https://doi.org/10.5281/zenodo.25672807) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25649351](https://doi.org/10.5281/zenodo.25649351) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25579943](https://doi.org/10.5281/zenodo.25579943) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579390](https://doi.org/10.5281/zenodo.25579390) |

## Cite

```bibtex
@misc{jung25579389,
  author = {Jung, Henry Chan},
  title = {Polynomial-Time 1/84-Maximin Share Allocations for Subadditive Valuations},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25729125}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
