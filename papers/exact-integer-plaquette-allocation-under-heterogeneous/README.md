# Exact Integer Plaquette Allocation Under Heterogeneous Error and Fatigue Weights in k-Dimensional Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25880037](https://doi.org/10.5281/zenodo.25880037) · [All versions: 10.5281/zenodo.25405141](https://doi.org/10.5281/zenodo.25405141) · [Zenodo record](https://zenodo.org/records/25880037)

**Keywords:** quantum routing, fault-tolerant swap network, k-dimensional grid, plaquette allocation, discrete convexity, resource allocation, crosstalk mitigation, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-dimensional grid

## Abstract

Question. During the final lockstep stage (a = k) of a center-rooted k-dimensional power-of-two grid, a failed edge e^(*) has P(v) strictly edge-disjoint partner plaquettes with heterogeneous real error rates and quadratic fatigue/crosstalk weights. What exact integer hit allocation h = (h₁, …, h_(P)) (∑_(p)h_(p) = μ_(k), optional caps 0 ≤ h_(p) ≤ u_(p)) minimizes total detour cost without altering the optimal (ΔD, ΔG) = (3μ_(k), 4μ_(k)) penalty? One-sentence answer. Because the partner plaquettes are strictly edge-disjoint, the penalty (3μ_(k), 4μ_(k)) is invariant under every allocation h. The allocation problem itself is the classical separable convex resource allocation problem (Gross 1956; Federgruen–Groenevelt 1986; Ibaraki–Katoh 1988): for α_(p) ∈ ℝ_(≥ 0), β_(p) ∈ ℝ_(> 0), and caps u_(p) ∈ ℤ_(≥ 0) with ∑_(p)u_(p) ≥ μ_(k), the objective ∑_p=1^P (α_p h_p + β_p h_p^2) is globally minimized by greedy marginal-cost allocation using Δ_(p)(x) = α_(p) + β_(p)(2x + 1) (and the capped linear model fills in ascending weight order). Our contribution is coupling this classical optimum with the penalty invariance of lockstep fault detours. Key idea. The discrete KKT water-filling condition max_(h_(p) > 0)Δ_(p)(h_(p) − 1) ≤ min_(h_(q) < u_(q))Δ_(q)(h_(q)) unifies homogeneous round-robin minimax balancing (α_(p) ≡ α, β_(p) ≡ β, uncapped) and heterogeneous capped hardware-aware routing in a single comparison-based rule. Exact scope. All results hold for any k ≥ 2, any single Stage-k failed edge with μ_(k) ≥ 1 and P(v) ≥ 1, any real weights w_(p), α_(p) ≥ 0 and β_(p) > 0, and any integer caps u_(p) ≥ 0 with ∑_(p)u_(p) ≥ μ_(k); ordering constraints and coupled multi-fault ordering remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-integer-plaquette-allocation-under-heterogeneous-reproduction-1.0.1.zip | 124,732 | `b16e889fc7690ae58a08dc19edccda1247d310a7f5970d7fff8f601f2739be48` | [Zenodo](https://zenodo.org/records/25880037/files/exact-integer-plaquette-allocation-under-heterogeneous-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-integer-plaquette-allocation-under-heterogeneous.pdf](Jung_2026_exact-integer-plaquette-allocation-under-heterogeneous.pdf) | 112,070 | `3ae47da5ece9277b403e96d236e6f33140a0770f6ecda4c230b08815084037b5` | [Zenodo](https://zenodo.org/records/25880037/files/Jung_2026_exact-integer-plaquette-allocation-under-heterogeneous.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq10.py` (-ISB, -ISBO): `QUAD steep_6_4 mu=6 alpha=(2, 2, 2, 2) beta=(1, 2, 4, 8) h=(3, 2, 1, 0) cost=33`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25880037](https://doi.org/10.5281/zenodo.25880037) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405144](https://doi.org/10.5281/zenodo.25405144) |

## Cite

```bibtex
@misc{jung25405141,
  author = {Jung, Henry Chan},
  title = {Exact Integer Plaquette Allocation Under Heterogeneous Error and Fatigue Weights in k-Dimensional Lockstep Fault Detours},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25880037}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
