# Pairing meal-delivery orders pays off, in a fixed-tour model, above one compatible order per six minutes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25632845](https://doi.org/10.5281/zenodo.25632845) · [All versions: 10.5281/zenodo.25021820](https://doi.org/10.5281/zenodo.25021820) · [Zenodo record](https://zenodo.org/records/25632845)

**Keywords:** meal delivery, order batching, dispatch, batch formation, Poisson arrivals, crossover rate, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Weng and Yu cast rider dispatch on a meal-delivery platform as a queueing problem, and Shi and Xu use networked queues to weigh batched transshipment through microhubs against direct delivery. We take the plainest form of the choice a delivery app makes between single and bundled delivery: a batch-formation stage, where an order waits for a partner, followed by a tour of fixed length, with unlimited riders. Compatible orders (orders that can share a tour) arrive as a Poisson process of rate δ per minute, and the mean wait to fill a batch of n is (n − 1)/(2δ) minutes. With a 12-minute single trip and an 18-minute paired tour, pairing saves 3 rider-minutes per order and raises rider capacity by the factor 4/3. Counting only the partner wait, averaged over the pair, against the rider time saved, the two are equal at δ^(*) = 1/6 compatible orders per minute, ten per hour; imposing a maximum hold timeout T does not change the sign of the net gain. The mean wait is 1/2 minute at δ = 1 and 10 minutes at δ = 1/20. A short program confirms these values in exact rational arithmetic. Tour times, arrival law and cost weights are modelling choices; delay inside the paired tour is not counted.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-055-meal-delivery-queue-reproduction-1.0.3.zip |  | `0afbf1b00922709714632b344f8d85c1699e5d713644c621cd7ba3f625d3ccaa` | [Zenodo](https://zenodo.org/records/25632845/files/mathematica-055-meal-delivery-queue-reproduction-1.0.3.zip?download=1) |
| Jung_2026_mathematica-055-meal-delivery-queue.pdf |  | `71c19e7f4c86a8af625a9a970b87156a2e3ef780a1943081cbd0af07058718d4` | [Zenodo](https://zenodo.org/records/25632845/files/Jung_2026_mathematica-055-meal-delivery-queue.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_meal_delivery_batching.py` (-ISB, -ISBO): `MEAL_DELIVERY_BATCHING_PASS cap_gain=4/3 save_ord=3 w_peak=1/2 w_off=10 delta_star=1/6 invalid_input=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25632845](https://doi.org/10.5281/zenodo.25632845) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25622073](https://doi.org/10.5281/zenodo.25622073) |

## Cite

```bibtex
@misc{jung25021820,
  author = {Jung, Henry Chan},
  title = {Pairing meal-delivery orders pays off, in a fixed-tour model, above one compatible order per six minutes},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25632845}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
