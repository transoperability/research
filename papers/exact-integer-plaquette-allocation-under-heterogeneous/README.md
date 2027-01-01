# Exact Integer Plaquette Allocation Under Heterogeneous Error and Fatigue Weights in k-Dimensional Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25405144](https://doi.org/10.5281/zenodo.25405144) · [All versions: 10.5281/zenodo.25405141](https://doi.org/10.5281/zenodo.25405141) · [Zenodo record](https://zenodo.org/records/25405144)

**Keywords:** quantum routing, fault-tolerant swap network, k-dimensional grid, plaquette allocation, discrete convexity, exact integer arithmetic, crosstalk mitigation, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-dimensional grid

## Abstract

Question. During the final lockstep stage (a = k) of a center-rooted k-dimensional power-of-two grid, a failed edge e^(*) has P(v) strictly edge-disjoint partner plaquettes with heterogeneous physical error rates and quadratic fatigue/crosstalk weights. What exact integer hit allocation h = (h₁, …, h_(P)) (∑_(p)h_(p) = μ_(k)) minimizes total detour cost without altering the optimal (ΔD, ΔG) = (3μ_(k), 4μ_(k)) penalty? One-sentence answer. Because the partner plaquettes are strictly edge-disjoint, the penalty (3μ_(k), 4μ_(k)) is invariant under every allocation h, and the separable convex objective ∑_p=1^P (α_p h_p + β_p h_p^2) (α_(p) ≥ 0, β_(p) > 0) is globally minimized in exact integer arithmetic by greedy marginal-cost allocation using Δ_(p)(x) = α_(p) + β_(p)(2x + 1) (while the capped linear model fills in ascending weight order). Why it is beautiful. The discrete KKT water-filling condition max_(h_(p) > 0)(α_(p) + β_(p)(2h_(p) − 1)) ≤ min_(q)(α_(q) + β_(q)(2h_(q) + 1)) unifies homogeneous round-robin minimax balancing (α_(p) ≡ α, β_(p) ≡ β) and heterogeneous hardware-aware routing in a single division-free integer law. Exact scope. All results hold unconditionally for any k ≥ 2, any single Stage-k failed edge with μ_(k) ≥ 1, any positive integer fatigue weights β_(p), and any nonnegative linear error weights α_(p); multi-edge overlapping faults remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-integer-plaquette-allocation-under-heterogeneous-reproduction-1.0.0.zip | 108,782 | `997526857d32aa6640e32794eb9595eac3dafdccaf7f3f091576f8255d5c3c77` | [Zenodo](https://zenodo.org/records/25405144/files/exact-integer-plaquette-allocation-under-heterogeneous-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-integer-plaquette-allocation-under-heterogeneous.pdf](Jung_2026_exact-integer-plaquette-allocation-under-heterogeneous.pdf) | 103,258 | `cb8f3196a3075a2768e807a1328f12e8722e73fe4c5dccab3b0d894f105540b8` | [Zenodo](https://zenodo.org/records/25405144/files/Jung_2026_exact-integer-plaquette-allocation-under-heterogeneous.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq10.py` (-ISB, -ISBO): `QUAD steep_6_4 mu=6 alpha=(2, 2, 2, 2) beta=(1, 2, 4, 8) h=(3, 2, 1, 0) cost=33`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405144](https://doi.org/10.5281/zenodo.25405144) |

## Cite

```bibtex
@misc{jung25405141,
  author = {Jung, Henry Chan},
  title = {Exact Integer Plaquette Allocation Under Heterogeneous Error and Fatigue Weights in k-Dimensional Lockstep Fault Detours},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405144}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
