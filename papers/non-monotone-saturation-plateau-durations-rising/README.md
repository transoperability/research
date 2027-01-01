# Non-Monotone Saturation of Plateau Durations and Rising Pre-Jump Ceilings Through Order 240

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25563773](https://doi.org/10.5281/zenodo.25563773) · [All versions: 10.5281/zenodo.25535623](https://doi.org/10.5281/zenodo.25535623) · [Zenodo record](https://zenodo.org/records/25563773)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, non-monotone saturation, plateau durations, rising pre-jump ceilings

## Abstract

We extend the exact rational audit of the breakdown staircase for the alternating m-th forward difference Φ_(m)(k, c) = (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from finite-difference order m = 90 through m = 240. Earlier work through m = 90 exposed eight plateaus (o = 0, …, 7) and saw the interior duration increment drop from 4 (o = 5) to 3 (o = 6), breaking the low-order quadratic 7 + C(o, 2) and leaving open whether durations continue growing sub-quadratically or flatten altogether. Across 6 ≤ m ≤ 240 we certify, within the search range k ≤ k₀(m) + 6 and 2 ≤ c − k ≤ 220 stated in Section 1, all 14 plateaus (o = 0, …, 13) and all 13 unit-step jump transitions 𝒥₁₃ = {10, 17, 25, 35, 48, 65, 85,107,131,156,180,204,229}. The twelve complete interior plateau durations are (7, 8, 10, 13, 17, 20, 22, 24, 25, 24, 24, 25) with first differences (+1, +2, +3, +4, +3, +2, +2, +1, −1, 0, +1): monotonicity itself fails at o = 10 (D₁₀ = D₁₁ = 24 < 25 = D₉), and the quadratic law overestimates D₁₂ by nearly a factor of three (73 vs. 25). The empirical jump density across the four observed “saturated” plateaus o ∈ {9, 10, 11, 12} (where D_(o) ∈ {24, 25}) is 4/98 = 2/49 ≈ 0.0408, giving an empirical tail density consistent with, but not proving, an asymptotic slope above 2 (2 + 2/49 ≈ 2.041). In contrast, the pre-jump window ceiling is non-decreasing across all 13 transitions, more than tripling from 11 to 35, while the reset length oscillates inside {2, 3, 4, 5, 6}. Every transition window, outer strict-positivity bracket, and searched higher-gap clearance is certified by pure standard-library exact rational and interval-integer scripts with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| non-monotone-saturation-plateau-durations-rising-reproduction-1.0.2.zip |  | `9eaff81f5ff65e1a70fc1f478a5571754c82c55811c590d7aa842acf67e79bda` | [Zenodo](https://zenodo.org/records/25563773/files/non-monotone-saturation-plateau-durations-rising-reproduction-1.0.2.zip?download=1) |
| Jung_2026_non-monotone-saturation-plateau-durations-rising.pdf |  | `d8650f9d88329bda2c3c7215b1a8e81c0e82978545c9156fcee04f93c55d51cd` | [Zenodo](https://zenodo.org/records/25563773/files/Jung_2026_non-monotone-saturation-plateau-durations-rising.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_allorders_h136.py`, `verify_h136.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_allorders_h136.py` (-ISB, -ISBO): `[PASS] AllOrders_m6..240_k0..k0+6_d2..220`
- `verify_h136.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25563773](https://doi.org/10.5281/zenodo.25563773) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25555698](https://doi.org/10.5281/zenodo.25555698) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25535624](https://doi.org/10.5281/zenodo.25535624) |

## Cite

```bibtex
@misc{jung25535623,
  author = {Jung, Henry Chan},
  title = {Non-Monotone Saturation of Plateau Durations and Rising Pre-Jump Ceilings Through Order 240},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25563773}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
