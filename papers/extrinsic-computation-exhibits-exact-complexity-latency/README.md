# Extrinsic computation exhibits exact complexity-latency tradeoffs near powers of two

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25828275](https://doi.org/10.5281/zenodo.25828275) · [All versions: 10.5281/zenodo.25828274](https://doi.org/10.5281/zenodo.25828274) · [Zenodo record](https://zenodo.org/records/25828275)

**Keywords:** extrinsic computation, circuit complexity, latency tradeoff, prefix-suffix networks, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Lu, He, Tang, and Ma (arXiv:2612.43582v1 [cs.IT], December 21, 2026), we establish and certify exact complexity-latency tradeoffs for extrinsic (all-but-one) computation circuits. First, for slack Δ + 1 = 2^(τ) − n + 2, the exact lower bound n(τ − ⌊log₂(Δ + 1)⌋) yields ω(n_(d)) whenever Δ_(d) = o(2^(d)) (and is non-trivial whenever τ − ⌊log₂(Δ + 1)⌋ > 0); at Δ = 1, it simplifies to (d − 1/2)2^(d) (20, 56,144,352 for d = 3, …, 6). Second, group-size padding (r_(i) ∈ {r, r − 1}) extends the sequence n = (1/2 + 2^(−Δ − 1))2^(h(n)) to the full interval [2^(d − 1) + 2, (1/2 + 2^(−Δ − 1))2^(d)] with leading coefficient (4 + 2^(1 − Δ))r − 5, and extends the dense-band family n = (2^(a) + 1)2^(a) to 2^(d − 1) + 2 ≤ n ≤ 2^(d − 1) + 2^(⌊(d − 1)/2⌋) with coefficient (3 + 2^(−k))r − 5 (handling k = 0 separately as a 0-layer top-down base case). Third, exact third-shell values (12, 18, 22, 27) yield excess (0, 3, 4, 6) above 3n − 6, and 7-port totals satisfy 31 + 11 = 42 and 35 + 11 = 46.

Open question. Closing the constant gap between the logarithmic lower bound and the group-padded upper bounds for general intermediate Δ, and sealing standalone CNF/MILP certificates for C^(*)(7, 3), C^(*)(8, 3), and the 7-port instance without optional third-party solvers. Start here. Run python3 -I -B verify_extrinsic_latency_bounds.py and test n = 9 at depth τ = 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_extrinsic-computation-exhibits-exact-complexity-latency.pdf |  | `fc97e2edf503c47718f8f365002e256f0be7b34b74587edb8e526b15eb42f6c2` | [Zenodo](https://zenodo.org/records/25828275/files/Jung_2026_extrinsic-computation-exhibits-exact-complexity-latency.pdf?download=1) |
| extrinsic-computation-exhibits-exact-complexity-latency-reproduction-1.0.0.zip |  | `ede241e5c1a0e76dbdd919610b0e5d712da876dbed813cc85a285640bad48452` | [Zenodo](https://zenodo.org/records/25828275/files/extrinsic-computation-exhibits-exact-complexity-latency-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_extrinsic_latency_bounds.c` (-O0, -O3): `PASS EXTRINSIC_LATENCY_BOUNDS checks=74`
- `verify_extrinsic_latency_bounds.lean`: ` Quot.sound]`
- `verify_extrinsic_latency_bounds.py` (-ISB, -ISBO): `PASS EXTRINSIC_LATENCY_BOUNDS checks=74`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828275](https://doi.org/10.5281/zenodo.25828275) |

## Cite

```bibtex
@misc{jung25828274,
  author = {Jung, Henry Chan},
  title = {Extrinsic computation exhibits exact complexity-latency tradeoffs near powers of two},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25828275}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
