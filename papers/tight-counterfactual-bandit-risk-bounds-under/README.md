# Tight Counterfactual Bandit Risk Bounds under Positive Quadrant Dependence

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25855897](https://doi.org/10.5281/zenodo.25855897) · [All versions: 10.5281/zenodo.25844691](https://doi.org/10.5281/zenodo.25844691) · [Zenodo record](https://zenodo.org/records/25855897)

**Keywords:** counterfactual bandits, positive quadrant dependence, e-values, conformal prediction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Answering the Section 7 open question of Zecchin and Simeone (arXiv:2612.48563v1) on exploiting partial dependence in risk-averse counterfactual bandits, we prove four sharp results. Under Pairwise Positive Quadrant Dependence (PQD), a Hybrid PQD-Staircase theorem tightens uniform worst-case failure probabilities quadratically from 1 − ν to (1 − ν)² (attained in the limit ν^(′) ↓ ν by an explicit 4-block PQD copula C_(ν^(′))^(*)) and to min (1 − ν, (K − 1)(1 − ν)²) for K ≥ 2 uniform actions (attained in the limit ν^(′) ↓ ν via a circle-arc coupling), while reducing exact discrete K = 3 and 9-bin relative-regret certificates by up to 2.22× and 25%, respectively. On non-pairwise average-baseline regret, continuous linear-ramp e-values beat all weighted Bonferroni Cartesian-threshold rules by an exact factor (K − 1)/2 for K ≥ 4. In finite samples at a context x, weighted split-conformal blow-up can be avoided on all actions by some weight vector exactly when ∑_(a)(N_(eff, a)(x) + 1)⁻¹ ≤ α, and a design-only simplex projection preserves validity and removes it on every action whose chosen floor reaches the required weight. Finally, an exact two-factor formula explains the > 1 + m₀/ϵ (12× at m₀ = 0.25, ϵ = 0.05, Z_(a) = 0.50) PC-RACP inflation in LLM routing.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_tight-counterfactual-bandit-risk-bounds-under.pdf](Jung_2026_tight-counterfactual-bandit-risk-bounds-under.pdf) | 140,943 | `dd605f896729c7479ba6a76a9aa24cdbee2b7c02d3e6a39f2c7c00a2ed4bbe76` | [Zenodo](https://zenodo.org/records/25855897/files/Jung_2026_tight-counterfactual-bandit-risk-bounds-under.pdf?download=1) |
| tight-counterfactual-bandit-risk-bounds-under-reproduction-1.0.2.zip | 160,296 | `2e7ed8fb69c30648309a19927f1d21dd88fe151f432ea21e5db278a03bffb1a4` | [Zenodo](https://zenodo.org/records/25855897/files/tight-counterfactual-bandit-risk-bounds-under-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_zecchin_simeone_2612_48563.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_zecchin_simeone_2612_48563.py` (-ISB, -ISBO): `VERDICT=PASS_ALL_EXACT_PURE_INTEGER`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25855897](https://doi.org/10.5281/zenodo.25855897) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25855103](https://doi.org/10.5281/zenodo.25855103) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25844692](https://doi.org/10.5281/zenodo.25844692) |

## Cite

```bibtex
@misc{jung25844691,
  author = {Jung, Henry Chan},
  title = {Tight Counterfactual Bandit Risk Bounds under Positive Quadrant Dependence},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25855897}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
