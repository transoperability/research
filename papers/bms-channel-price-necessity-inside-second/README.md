# A second-order Abel cone criterion for BMS channel price necessity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25858462](https://doi.org/10.5281/zenodo.25858462) · [All versions: 10.5281/zenodo.25828187](https://doi.org/10.5281/zenodo.25828187) · [Zenodo record](https://zenodo.org/records/25858462)

**Keywords:** binary memoryless symmetric channels, channel price, Abel convex order, information theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Shrinivas Kudekar and Rüdiger Urbanke (Degree Scaling Near Capacity for Uncoupled LDPC Ensembles under Belief Propagation, arXiv:2612.39978v1 [cs.IT], December 23, 2026) define a channel price L_(c), show that equal-price families of equal capacity admit subexponential degrees, determine the optimal exponential degree-growth exponent for families containing the BEC, and ask, for two channels of equal capacity, whether equality of prices is also necessary for subexponential degrees. The present note does not reprove these results; it isolates an entropy-separation criterion inside a second-order Abel cone, which by itself does not imply L_(b) ≠ L_(c). We give four results with complete scope separation: (1) explicit definitions of tanh moments m_(j)(z), entropy weights w_(j), weighted differences u_(j) = w_(j)β_(j), weighted Abel sums S_(k) and T_(ℓ) (distinct from unweighted sequence-level sums S_(k)^(β), T_(ℓ)^(β)), and gaps g^((k))(z), together with the corrected finite-horizon Abel identities, alternating-tail bound, and dominated-convergence passage establishing H(b ⊞ z) − H(c ⊞ z) ≥ (−u₁)g⁽¹⁾(z) inside the cone (u₁ < 0, T_(ℓ) ≥ 0); (2) the identities g^((k))(BSC_(a) ⊞ BSC_(b)) = (1 − r²)r^(2k) (r = ab, check operation ⊞) and g^((k))(BSC_(a) ⊛ BSC_(b)) = (1 − a²)(1 − b²)F_(k)(a, b) (⊛ combines two conditionally independent observations of one bit) for an explicit rational function F_(k), whose lower bound F_k(a,b)≥ X^2k+(1)/(4)b^2k, with X = a(1 − b²), is verified only on finite rational grids for k = 1, 2; (3) a self-contained conditional j₀ = 2 separation proof via the explicit j = 2 Abel sum under β₁ = 0, β₂ < 0 (whose equal-capacity, equal-m₁ channel pair remains unconstructed); and (4) an all-r ≥ 2 algebraic proof of strict monotonicity for r(r + 1)/(3r − 1) alongside the r = 2 BEC degree-constant comparison between 31/25 = 1.24 (lower) and 1.26993… (construction) in Kudekar–Urbanke §4.1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_bms-channel-price-necessity-inside-second.pdf](Jung_2026_bms-channel-price-necessity-inside-second.pdf) | 118,121 | `796d92f46b2ea585ee520bff420c85bc4b784fb26e37b70fc60db901ad816db7` | [Zenodo](https://zenodo.org/records/25858462/files/Jung_2026_bms-channel-price-necessity-inside-second.pdf?download=1) |
| bms-channel-price-necessity-inside-second-reproduction-1.0.3.zip | 139,072 | `5a68a683521f403fb8a75a7bac1efc4830bbcd4a979232d7879fc480a21b0cd8` | [Zenodo](https://zenodo.org/records/25858462/files/bms-channel-price-necessity-inside-second-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_bms_price_cone_gap_combining.c`, `verify_bms_price_cone_gap_combining.lean`, `verify_bms_price_cone_gap_combining.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_bms_price_cone_gap_combining.c` (-O0, -O3): `ALL_PASS_BMS_PRICE_CONE`
- `verify_bms_price_cone_gap_combining.lean`: `'BMSPriceConeGapCombining.concrete_cone_vs_two_sign_change_witness' does not depend on any axioms`
- `verify_bms_price_cone_gap_combining.py` (-ISB, -ISBO): `ALL_PASS_BMS_PRICE_CONE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25858462](https://doi.org/10.5281/zenodo.25858462) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25855283](https://doi.org/10.5281/zenodo.25855283) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25834900](https://doi.org/10.5281/zenodo.25834900) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828188](https://doi.org/10.5281/zenodo.25828188) |

## Cite

```bibtex
@misc{jung25828187,
  author = {Jung, Henry Chan},
  title = {A second-order Abel cone criterion for BMS channel price necessity},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25858462}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
