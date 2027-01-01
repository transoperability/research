# Consistency Boundaries and Three-Player FIP in Weight-Scaled Congestion Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-31 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25834352](https://doi.org/10.5281/zenodo.25834352) · [All versions: 10.5281/zenodo.25578828](https://doi.org/10.5281/zenodo.25578828) · [Zenodo record](https://zenodo.org/records/25834352)

**Keywords:** congestion games, resource-dependent weights, weight-scaled payoffs, consistency, finite improvement property, potential games, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We advance the classification of consistent function classes and finite-improvement thresholds for singleton congestion games with resource-dependent weights and weight-scaled payoffs (RDWS) introduced by Siialov, Suzdaltsev, and Zhukov (arXiv:2612.37137v1, 22 December 2026), building upon our prior releases. First, complementing the affine exact potential of Harks, Klimm, and Möhring (re-verified as a baseline for arbitrary strategy sets), we construct explicit multiplicative ordinal potentials ∏_(r)(k_(r) + ℓ_(r)) and ∏_(r)(b_(r) − ℓ_(r)) upgrading the Section 4.3 PNE consistency of the common-numerator hyperbolic families 𝒞₁ = {μ/(k_(r) + x)} and 𝒞₂ = {a/(b_(r) − x)} to the Finite Improvement Property (FIP) for singleton strategies. Second, we refute singleton RDWS consistency for nonnegative degree- ≤ 2 polynomials 𝒫₂⁺ via an explicit 4-player, 4-resource universal-availability instance with 0/256 PNEs (both with one quadratic plus three affine resources, minimum relative deviation gain 20/6000 = 1/300, and perturbed to all strictly quadratic resources, minimum relative deviation gain 373,720/244,636,281 > 1/700). Third, we refute the singleton RDWS transfer of the Harks–Klimm shifted common-rate exponential family {a_(r)e^(ϕx) + b_(r): a_(r), b_(r) ≥ 0} (leaving the resource-independent theorem of intact) via an explicit 0/256-PNE instance at ϕ = ln 2 (minimum relative deviation gain 693/128,300). Fourth, we prove universal curvature-inversion inequalities on the 4-player Proposition 5 architecture obstructing all unshifted exponentials {a_(r)e^(ϕ_(r)x)}, all pure monomials {a_(r)x^(p_(r))}, and 4-player resource-specific utilities {μ_(r)/x}. Fifth, complementing the 5-player two-resource cycles of Propositions 2 and 3 in, we prove universal FIP for all n ≤ 3 players on m = 2 resources in singleton RDWS games for positive nondecreasing costs or positive nonincreasing utilities (without own-weight monotonicity, and with arbitrary fixed background loads) by classifying all 56 directed simple cycles on Q₃ into 54 one-player monotonicity contradictions and 2 exact-cancellation 6-cycles. No prior derivation of these new results was found in a limited search of arXiv, Zenodo, and GitHub (searched 31 December 2026). All finite counterexamples and Q₃ cycle checks are certified by a standalone pure-integer Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| polynomial-equilibrium-bounds-power-utility-consistency-reproduction-1.0.6.zip |  | `86114ba6484a114161f06975d566128dfb308262292900326cfb0d9049260805` | [Zenodo](https://zenodo.org/records/25834352/files/polynomial-equilibrium-bounds-power-utility-consistency-reproduction-1.0.6.zip?download=1) |
| Jung_2026_polynomial-equilibrium-bounds-power-utility-consistency.pdf |  | `de86f1364dc5399fefc6457c46b98dcfa4465c857de7182377ffcff7548bfcc8` | [Zenodo](https://zenodo.org/records/25834352/files/Jung_2026_polynomial-equilibrium-bounds-power-utility-consistency.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_rdws_consistency.py` (-ISB, -ISBO): `ALL_CHECKS_PASS 5/5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25834352](https://doi.org/10.5281/zenodo.25834352) |
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25832107](https://doi.org/10.5281/zenodo.25832107) |
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25819624](https://doi.org/10.5281/zenodo.25819624) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25683650](https://doi.org/10.5281/zenodo.25683650) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673032](https://doi.org/10.5281/zenodo.25673032) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651351](https://doi.org/10.5281/zenodo.25651351) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578829](https://doi.org/10.5281/zenodo.25578829) |

## Cite

```bibtex
@misc{jung25578828,
  author = {Jung, Henry Chan},
  title = {Consistency Boundaries and Three-Player FIP in Weight-Scaled Congestion Games},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25834352}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
