# Exact Thresholds and Capacity Bounds in Fixed-Tour Meal-Delivery Batching

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25862708](https://doi.org/10.5281/zenodo.25862708) · [All versions: 10.5281/zenodo.25421567](https://doi.org/10.5281/zenodo.25421567) · [Zenodo record](https://zenodo.org/records/25862708)

**Keywords:** meal delivery, order batching, optimal batch size, in-tour delay, queueing capacity, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a fixed-tour meal-delivery model (doi:10.5281/zenodo.25078528), pairing n = 2 orders (τ₁ = 12, τ₂ = 18 min) with unlimited riders and zero in-tour delay pays off above δ^(*) = 1/6 compatible orders per minute (10/hr). We relax each of the three modelling assumptions in turn, in exact rational arithmetic over ℚ;– keep the remaining assumptions fixed, and then combines in-tour delay and batch size under equally spaced drops. First, accounting for in-tour drop delay Δ_(tour) = (d₁ + τ₂ − 2τ₁)/2 and customer-to-rider weight α > 0 shifts the crossover to δ^(*)(α) = α/(2(s − αΔ_(tour))) when αΔ_(tour) < s, and yields non-positive net benefit for every δ > 0 when αΔ_(tour) ≥ s (at d₁ = 12, τ₂ = 18, pairing never yields a positive net benefit for α ≥ 1). Second, generalizing from n = 2 to arbitrary batch size n ≥ 1 under affine tour times τ_(n) = τ₀ + cn (τ₀ = c = 6, keeping α = 1, Δ_(tour) = 0, K = ∞) yields a strictly discrete-convex per-order cost C(n, δ) = (n − 1)/(2δ) + c + τ₀/n whose optimizer n^(*)(δ) is unique off the thresholds and jumps from n to n + 1 at δ_(n → n + 1)^(*) = n(n + 1)/(2τ₀), where n and n + 1 tie; at the baseline dinner peak δ = 1, n ∈ {3, 4} tie at 9 min, strictly beating n = 2 (9.5 min). Third, with K finite riders, workload stability extends sustainable throughput from K/τ₁ to 2K/_2 = (4)/(3)(K/_1), stabilizing the capacity-extension window [K/τ₁, 2K/τ₂) where solo dispatch blows up; mean waits in the true K-rider system have no M/D/1 closed form and are not claimed. Fourth, when affine tours have equally spaced drops d_(i)^((n)) = 6(i + 1), the unified α-weighted cost imposes an arrival-rate-independent ceiling n(n + 1) ≥ 2/α and shifts the dinner-peak optimum from n^(*) = 3 (α = 1/4) to n^(*) = 2 (α ∈ {1/3, 1/2, 2/3, 3/4}) and n^(*) = 1 (α ≥ 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tour-delay-optimal-batch-size-finite-reproduction-1.0.1.zip | 118,814 | `f672bc391b84d560d647282dc58acf2d5a9ed973da29df62292cb423ef57d1c8` | [Zenodo](https://zenodo.org/records/25862708/files/tour-delay-optimal-batch-size-finite-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_tour-delay-optimal-batch-size-finite.pdf](Jung_2026_tour-delay-optimal-batch-size-finite.pdf) | 107,010 | `3c24dc7e2e8d15178a8d94b2ed2449c2e0598a6b5b83b04b297584a626cc853b` | [Zenodo](https://zenodo.org/records/25862708/files/Jung_2026_tour-delay-optimal-batch-size-finite.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `MEAL_DELIVERY_H1_PASS | alpha_cases=6 | batch_thresh=5 | cap_window=3 | unified_cases=6 | negative_controls=3 | ast=0/0/`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25862708](https://doi.org/10.5281/zenodo.25862708) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25421568](https://doi.org/10.5281/zenodo.25421568) |

## Cite

```bibtex
@misc{jung25421567,
  author = {Jung, Henry Chan},
  title = {Exact Thresholds and Capacity Bounds in Fixed-Tour Meal-Delivery Batching},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25862708}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
