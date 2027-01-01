# Naked-Core Revival and Local-Star Immunity in Multi-Apex Wheel and Fan Hub Clusters under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-27 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25688395](https://doi.org/10.5281/zenodo.25688395) · [All versions: 10.5281/zenodo.25313126](https://doi.org/10.5281/zenodo.25313126) · [Zenodo record](https://zenodo.org/records/25688395)

**Keywords:** avg-EQ, multi-apex wheel, multi-apex fan, silver ratio, hedonic games, wheel and fan clusters, strict core, apex clique, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

We prove an exact stability reversal when a single universal apex in Wheel and Fan hub clusters is replaced by a k-apex clique K_(k) (k ≥ 2) under the average-based equal-treatment (avg-EQ) altruistic hedonic game of Kerkmann et al., forming W^((k, r)) = K_(k) + C_(r) (r ≥ 3) and F^((k, r)) = K_(k) + P_(r) (r ≥ 2) of core order m = k + r. First, for naked-core deviations H against the maximally extended core M_(H) at all-P_(s) branch order N = (s + 1)m, apex-clique sharing revives naked-core collapse at N = 2m: at N = 2m, m(m + 1)(u_(a)(M_(W)) − u_(a)(W)) equals P_(W)(k, r) = r³ − (k + 2)r² − (3k² + 1)r − k³ + 3k² + 2k, which is negative exactly in the collapse band whose asymptotic boundary is r/k < 1 + √(2) (the silver ratio, from c³ − c² − 3c − 1 = (c + 1)(c² − 2c − 1) = 0) and reviving Fan naked-core collapse for 2 ≤ r ≤ r_(F)^(*)(k) (e.g. r ∈ {2, 3, 4, 5} at k = 2), while every Fan rim vertex unconditionally prefers F^((k, r)) over M_(F) for all k ≥ 2. Second, for a heavy rim hub v₀ of W^((k, r)), or a heavy rim endpoint v₀ of F^((k, r)), carrying p_(v) ≥ 1 pendant P₁ leaves at minimal order N = p_(v) + 2m − 1, the scaled local-star payoff gap has p_(v)-slope (k − 2)(r − 3) + 2 in W^((k, r)) (r ≥ 4) and (k − 2)(r − 2) + 1 in F^((k, r)) (r ≥ 3); at an interior Fan hub with ε ∈ {0, 1, 2} rim neighbors that are endpoints the slope is (k − 2)(r − 3) + 2 − ε, and the gap stays positive for every k ≥ 2. Specifically, W^((k, 3)), F^((k, 2)), the middle hub of F^((k, 3)) (ε = 2), and heavy-apex W^((k, r)) and F^((k, r)) satisfy exact p-invariance at (k + 2)(k + 3), (k + 1)(k + 2), (k + 2)(k + 3), and m(m − 1), respectively. Consequently, k ≥ 2 makes every nonconstant heavy-rim p_(v)-slope strictly positive (≥ 2 in W^((k, r)) for r ≥ 4, ≥ 1 at Fan rim endpoints for r ≥ 3 and at interior Fan hubs for r ≥ 4), permanently annihilating all heavy-rim local-star collapses in the single-heavy-hub configuration. All closed-form identities (GRID_CHECKS=2292, including interior Fan rim positions), Fan rim exact gaps for k ≥ 1 (FAN_RIM_CHECKS=714, including 595 unconditional-negativity checks for k ≥ 2), r_(F)^(*)(k) checks (R_F_STAR_CHECKS=8), the W^((1, 6)) weak-blocking threshold check (p_(v) ∈ {75, 76, 77}), and 8 exhaustive connected-coalition SC(G) instances are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| naked-core-revival-local-star-immunity-reproduction-1.0.8.zip |  | `544bbf59c1c9bf64b0adc3f92386c5ca3eee2ab45a05923829beb0dcdb8c35ad` | [Zenodo](https://zenodo.org/records/25688395/files/naked-core-revival-local-star-immunity-reproduction-1.0.8.zip?download=1) |
| Jung_2026_naked-core-revival-local-star-immunity.pdf |  | `9feff9f19e2c9e13ddc9603e11418f256ac0aa5d909af23a87544761b87fe4a7` | [Zenodo](https://zenodo.org/records/25688395/files/Jung_2026_naked-core-revival-local-star-immunity.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_multi_apex_wheel_fan_avg_eq.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multi_apex_wheel_fan_avg_eq.py` (-ISB, -ISBO): `MULTI_APEX_VERIFIED AST=0/0/0/0 GRID_CHECKS=2292 FAN_RIM_CHECKS=714 R_F_STAR_CHECKS=8 INTERIOR_FAN_CHECKS=672 THRESHOLD_`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-27 | [10.5281/zenodo.25688395](https://doi.org/10.5281/zenodo.25688395) |
| 1.0.7 | 2026-12-27 | [10.5281/zenodo.25683214](https://doi.org/10.5281/zenodo.25683214) |
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25673894](https://doi.org/10.5281/zenodo.25673894) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25658287](https://doi.org/10.5281/zenodo.25658287) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25615311](https://doi.org/10.5281/zenodo.25615311) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25581864](https://doi.org/10.5281/zenodo.25581864) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25549208](https://doi.org/10.5281/zenodo.25549208) |

## Cite

```bibtex
@misc{jung25313126,
  author = {Jung, Henry Chan},
  title = {Naked-Core Revival and Local-Star Immunity in Multi-Apex Wheel and Fan Hub Clusters under avg-EQ},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25688395}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
