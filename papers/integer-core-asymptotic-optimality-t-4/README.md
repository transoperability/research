# Integer-Core Asymptotic Optimality and t=4 Reproof for Coloring Channels

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25826970](https://doi.org/10.5281/zenodo.25826970) · [All versions: 10.5281/zenodo.25826969](https://doi.org/10.5281/zenodo.25826969) · [Zenodo record](https://zenodo.org/records/25826970)

**Keywords:** coloring channels, zero-error capacity, uniform sunflower, independence polynomial, integer core, extremal combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Bariffi, Cohen, Wachter-Zeh, and Yaakobi (arXiv:2612.27023v1, 2026) bounded the zero-error capacity parameter Θ(t, c) of coloring channels by 1.695 Θ_(sun)^(ℝ)(t, c) (Theorem VII.9) and left integer-core asymptotic optimality open in §VIII. Replacing the real core threshold by the integer-core threshold z_(int) = 1/Θ_(sun)(t, c) in their splitting lemmas, we prove four results. (1) For all t ≥ 3 and c ≥ 3, we establish the exact integer-core split bound Θ(t, c) ≤ (1 − c/Θ_(sun)(t, c))^(−(b_(sun)(t, c) − 1))Θ_(sun)(t, c) with b_(sun)(t, c) = ⌈tc/Θ_(sun)(t, c)⌉ ≥ 2. (2) For all t ≥ 3 and c ≥ 3, we prove the sharp uniform real-to-integer sunflower ratio _sun(t,c)>(2)/(3)^R_sun(t,c) (with fixed-c limit (c − 1)/c, attained at c = 3). (3) For all t ≥ 4 and c ≥ 3, we deduce uniform integer-core asymptotic optimality Θ(t, c) = (1 + O((ln²t)/t))Θ_(sun)(t, c) and fixed-c convergence to 1. (4) We include an independent algebraic and K₄-matching-compensated reproof of Conjecture VII.14 for t = 4 and all c ≥ 3 with uniqueness, explicitly crediting prior full resolution by AFTD OP-3937 (22 December 2026) and large-t unequal-size work in arXiv:2612.29650.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| integer-core-asymptotic-optimality-t-4-reproduction-1.0.0.zip |  | `3b93a39d25d1a7b24f708b8334afbd7869578c72906f8b09c665cedca0f35b72` | [Zenodo](https://zenodo.org/records/25826970/files/integer-core-asymptotic-optimality-t-4-reproduction-1.0.0.zip?download=1) |
| Jung_2026_integer-core-asymptotic-optimality-t-4.pdf |  | `f0ea27eafb6c0c992138c9212dcbb359bf01dac47de6b87f2fc6a74da5d386d3` | [Zenodo](https://zenodo.org/records/25826970/files/Jung_2026_integer-core-asymptotic-optimality-t-4.pdf?download=1) |

## Machine check before release

- `verify_sunflower_capacity.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_sunflower_capacity.lean`: `'AlphaPkg284.thm16_uniform_ratio_case2_witness' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_sunflower_capacity.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25826970](https://doi.org/10.5281/zenodo.25826970) |

## Cite

```bibtex
@misc{jung25826969,
  author = {Jung, Henry Chan},
  title = {Integer-Core Asymptotic Optimality and t=4 Reproof for Coloring Channels},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826970}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
