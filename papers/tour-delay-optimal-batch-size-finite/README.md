# In-Tour Delay, Optimal Batch Size, and Finite-Rider Capacity in Fixed-Tour Meal-Delivery Batching

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25421568](https://doi.org/10.5281/zenodo.25421568) · [All versions: 10.5281/zenodo.25421567](https://doi.org/10.5281/zenodo.25421567) · [Zenodo record](https://zenodo.org/records/25421568)

**Keywords:** meal delivery, order batching, optimal batch size, in-tour delay, queueing capacity, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a fixed-tour meal-delivery model (doi:10.5281/zenodo.25078528), pairing n = 2 orders (τ₁ = 12, τ₂ = 18 min) with unlimited riders and zero in-tour delay pays off above δ^(*) = 1/6 compatible orders per minute (10/hr). We relax all three modelling assumptions in exact rational arithmetic over ℚ. First, accounting for in-tour drop delay Δ_(tour) = (d₁ + τ₂ − 2τ₁)/2 and customer-to-rider weight α > 0 shifts the crossover to δ^(*)(α) = α/(2(s − αΔ_(tour))) when αΔ_(tour) < s, and collapses feasibility completely when αΔ_(tour) ≥ s (at d₁ = 12, τ₂ = 18, pairing never pays for α ≥ 1). Second, generalizing from n = 2 to arbitrary batch size n ≥ 1 under affine tour times τ_(n) = τ₀ + cn (τ₀ = c = 6) yields a strictly discrete-convex per-order cost C(n, δ) = (n − 1)/(2δ) + c + τ₀/n whose unique optimizer n^(*)(δ) jumps from n to n + 1 at δ_(n → n + 1)^(*) = n(n + 1)/(2τ₀); at the baseline dinner peak δ = 1, n ∈ {3, 4} tie at 9 min, strictly beating n = 2 (9.5 min). Third, with K finite riders in an M/D/1 dispatch queue, pairing extends sustainable throughput from K/τ₁ to 2K/_2 = (4)/(3)(K/_1), stabilizing the capacity-extension window [K/τ₁, 2K/τ₂) where solo dispatch blows up.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tour-delay-optimal-batch-size-finite-reproduction-1.0.0.zip | 93,654 | `28a64126f75a9f2792ed1f417de0fa75ebd0ca953149b3d86951e5a3116b3666` | [Zenodo](https://zenodo.org/records/25421568/files/tour-delay-optimal-batch-size-finite-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_tour-delay-optimal-batch-size-finite.pdf](Jung_2026_tour-delay-optimal-batch-size-finite.pdf) | 87,846 | `37540a8e39541815a32b08253319691397fbe12dd8ae27343d0179efb309e5eb` | [Zenodo](https://zenodo.org/records/25421568/files/Jung_2026_tour-delay-optimal-batch-size-finite.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `MEAL_DELIVERY_H1_PASS | alpha_cases=6 | batch_thresh=5 | cap_window=3 | negative_controls=3 | ast=0/0/0/0/0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25421568](https://doi.org/10.5281/zenodo.25421568) |

## Cite

```bibtex
@misc{jung25421567,
  author = {Jung, Henry Chan},
  title = {In-Tour Delay, Optimal Batch Size, and Finite-Rider Capacity in Fixed-Tour Meal-Delivery Batching},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25421568}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
