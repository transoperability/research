# Full-Range Outlier Realizability, Even-GCD 2-adic Carry Ladders, and Multi-Negative Bounded-Weight Heights on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25546591](https://doi.org/10.5281/zenodo.25546591) · [All versions: 10.5281/zenodo.25444007](https://doi.org/10.5281/zenodo.25444007) · [Zenodo record](https://zenodo.org/records/25546591)

**Keywords:** two-plane gravitational lensing, Lorentz cut cone, bounded-weight extremal height, large-outlier realizability, even GCD, 2-adic carry ladder, Frobenius absorption, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We advance both open problems of on bounded-weight extremal heights H_(U)^(*)(p, q) on the Lorentz cut-cone boundary of two-plane gravitational lensing for multi-negative partitions q = (q₁, …, q_(s)) (s ≥ 2, q_(j) ≥ 2, Q = ∑_j=1^s q_j, G = gcd (q₁, …, q_(s))) across all outlier fractions γ ∈ (0, 1) and both odd and even shared moduli G. First, we construct a mixed outlier-plus-unit-prefix (r + s) × (r + s) block-triangular orbit basis () in which the macroscopic outlier E acts as the primary weight absorber while a bounded unit-weight prefix supplies full-rank positive-block rows. This removes the small-outlier restriction γ < 1 − q_(s)/Q of, proving that under the stated annihilator, divisibility, and residual-shift hypotheses zero finite-horizon rank obstructions arise anywhere on the open unit interval γ ∈ (0, 1) in either the annihilated or trapped regime (). Second, for arbitrary even shared moduli G = 2^(a)G_(odd) (a ≥ 1) with mixed-parity thin components, we establish the Even-GCD 2-adic Carry-Ladder Dichotomy (): for any even weight cap U ≥ 2 (such as U = 2 or U = 4), a single odd base component b₂ ≡ 1 (mod G) paired with ⌈log_(U)G⌉ − 1 even geometric powers b_(j + 2) ≡ U^(j) (mod G) annihilates ℤ/Gℤ at the information-theoretically optimal count t_(glob) = ⌈log_(U)G⌉; conversely, whenever the background blocks satisfy 2^(v) ∣ p_(bg) (in particular for p_(bg) = 2G) and all thin components satisfy v₂(b_(j)) ≥ v for some 1 ≤ v ≤ a, every outlier E with v₂(E) < v is permanently trapped on a 2-adic valuation lower-bound staircase u_(E) ≥ 2^(v − v₂(E)) (with H_(U)^(*) = +∞ if U < 2^(v − v₂(E))). Representative finite instances of these constructions and obstructions are certified in exact rational arithmetic via a standalone zero-dependency Python verifier executing 65 exact finite checks, tracking 14 full-rank Bareiss determinants in the large-outlier regime up to γ = 0.92, 17 even-G sumset certifications, and 56 negative-control obstructions.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_full-range-outlier-realizability-even-gcd.pdf](Jung_2026_full-range-outlier-realizability-even-gcd.pdf) | 159,170 | `b7c7be81e52ce6bbe5139631215322d3abfa0317510aa28739f7ed5abf611185` | [Zenodo](https://zenodo.org/records/25546591/files/Jung_2026_full-range-outlier-realizability-even-gcd.pdf?download=1) |
| full-range-outlier-realizability-even-gcd-reproduction-1.0.2.zip | 200,954 | `8482f52ad3a7bb9901b58a556f9614fba2e843cc2a3ebd1aff996f88d3abdb17` | [Zenodo](https://zenodo.org/records/25546591/files/full-range-outlier-realizability-even-gcd-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_fullrange_2adic.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_fullrange_2adic.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: total_checks=65, full_rank_dets=14, sumsets=17, negative_controls=56`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25546591](https://doi.org/10.5281/zenodo.25546591) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510653](https://doi.org/10.5281/zenodo.25510653) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25444008](https://doi.org/10.5281/zenodo.25444008) |

## Cite

```bibtex
@misc{jung25444007,
  author = {Jung, Henry Chan},
  title = {Full-Range Outlier Realizability, Even-GCD 2-adic Carry Ladders, and Multi-Negative Bounded-Weight Heights on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25546591}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
