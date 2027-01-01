# Intermediate-Regime Pareto Frontier in Online Conformal Prediction

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25831334](https://doi.org/10.5281/zenodo.25831334) · [All versions: 10.5281/zenodo.25825671](https://doi.org/10.5281/zenodo.25825671) · [Zenodo record](https://zenodo.org/records/25831334)

**Keywords:** online conformal prediction, training-conditional coverage, long-term coverage, Pareto frontier, distribution drift, log barrier, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Liang, Ren, and Chen (arXiv:2612.42565v1, 2026) asked in their Discussion (§6) how the sharp tradeoff {(α_(lt), α_(tc)): α_(tc) ≤ min (1/2, 1 − α_(lt))} between adversarial long-term and training-conditional coverage evolves under nonstationary and dependent streams. We prove an exact finite-sample conservation identity for binary miscoverage (Proposition 1). We also state, without proof and with no claim that they hold, five statements on the intermediate regime: product bounds with constant α(1 − α)/2 (Unproved statement 1), an intermediate Pareto polytope, last-iterate degeneracy and an L^(q) elbow at q = 3 (Unproved statement 2), a log-barrier wrapper with an adaptive window (Unproved statements 3 and 4), and a (1 − β)/12 RMSE exponent gap over fixed windows (Unproved statement 5).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_intermediate-regime-pareto-frontier-online-conformal.pdf |  | `8a97d75f4ea061fb00dbe4b6c5c10026af02b27845e995b6cfd2138fa4571055` | [Zenodo](https://zenodo.org/records/25831334/files/Jung_2026_intermediate-regime-pareto-frontier-online-conformal.pdf?download=1) |
| intermediate-regime-pareto-frontier-online-conformal-reproduction-1.0.1.zip |  | `1dea2f8d1f0159ae14f6fd7e6b553f2534794361dd2cca87919e6252e11c74f8` | [Zenodo](https://zenodo.org/records/25831334/files/intermediate-regime-pareto-frontier-online-conformal-reproduction-1.0.1.zip?download=1) |

## Machine check before release

- `OnlineConformalPareto.lean`: `'OnlineConformalPareto.last_iterate_degeneracy_gap' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_online_conformal_pareto.c` (-O0, -O3): `ALL_5_MODULES_PASS: ONLINE_CONFORMAL_PARETO_2612_42565`
- `verify_online_conformal_pareto.py` (-ISB, -ISBO): `ALL_5_MODULES_PASS: ONLINE_CONFORMAL_PARETO_2612_42565`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25831334](https://doi.org/10.5281/zenodo.25831334) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25825672](https://doi.org/10.5281/zenodo.25825672) |

## Cite

```bibtex
@misc{jung25825671,
  author = {Jung, Henry Chan},
  title = {Intermediate-Regime Pareto Frontier in Online Conformal Prediction},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25831334}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
