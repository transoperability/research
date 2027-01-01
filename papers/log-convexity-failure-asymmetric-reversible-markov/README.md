# Log-Convexity Failure in Asymmetric Reversible Markov Temporal Information

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25856807](https://doi.org/10.5281/zenodo.25856807) · [All versions: 10.5281/zenodo.25856806](https://doi.org/10.5281/zenodo.25856806) · [Zenodo record](https://zenodo.org/records/25856807)

**Keywords:** temporal information, Markov chains, log-convexity, screening law, bidirectional information, age-lead value, B2AGI, Transoperability, Theory of Transoperability, ToT, age--lead value

## Abstract

We sharpen the spectral and structural theory of temporal information T(d) = I(X_(t); X_(−∞)^(t − d)) introduced by Wojciech Szpankowski and Ugo Vaccaro (arXiv:2612.48381v1, submitted December 30, 2026). First, we establish an exact dichotomy for stationary two-state reversible Markov chains with second eigenvalue λ ∈ (−1, 1) {0} and stationary distribution (p, q): symmetric chains (p = 1/2) have vanishing odd Taylor coefficients and strictly positive even coefficients, so they preserve log-convexity and admit a positive spectral representation, whereas every asymmetric chain (p ≠ 1/2) has universal coefficients c₂(p, q) = 1/2 and c₃(p, q) = −(p − q)²/(6pq) < 0, violating T(d)² ≤ T(d − 1)T(d + 1) for all sufficiently large d ≥ 2 inside the convergence region max (q/p, p/q)|λ|^(d) < 1 when λ ∈ (0, 1) (and for all sufficiently large odd d when λ ∈ (−1, 0)). We certify the positive-semidefinite reversible witness P = (1)/(5)(smallmatrix2&31&4smallmatrix) at d = 2, where T(2)²/(T(1)T(3)) ≈ 1.0339. Second, addressing Discussion Open Problem (ii), we derive a two-sided finite-difference sandwich showing that 2-monotonicity suffices for the O(d^(−(α + 1))) screening law under power-law decay, together with an abstract 1-monotone staircase sequence of order Θ(d^(−α)) whose relative decrement stays identically 1 − 2^(−α) (separating process realizability and exact ∼ Cd^(−α) sharpness as open). Third, addressing Discussion Open Problem (iv), we prove that every order-1 Markov chain satisfies T_(bi)(d) = 2T(d) − T(2d) ∈ [T(d), 2T(d)], whose signed spectral measure ν_(bi) = 2ν − sq_(*)ν acquires negative mass at τ whenever (√()) > 2(), and we establish a strict age–lead synergy gap V(d, 2) ≥ 1 − H_(b)(q) > 0 = T(d) + T(d + 1) for a masked-shift process. All arithmetic checks are certified by a standalone pure-integer verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_log-convexity-failure-asymmetric-reversible-markov.pdf](Jung_2026_log-convexity-failure-asymmetric-reversible-markov.pdf) | 104,316 | `325595a9f47ae6d51eeb6c87fcf6d4161b8a71f9c6a9b074176ccd3576d9ad70` | [Zenodo](https://zenodo.org/records/25856807/files/Jung_2026_log-convexity-failure-asymmetric-reversible-markov.pdf?download=1) |
| log-convexity-failure-asymmetric-reversible-markov-reproduction-1.0.0.zip | 116,734 | `c428d1779048109a441b07580bde7878fb1b38f8fbe6bfbae310a47ec48a8c05` | [Zenodo](https://zenodo.org/records/25856807/files/log-convexity-failure-asymmetric-reversible-markov-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verify_temporal_info.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_temporal_info.py` (-ISB, -ISBO): `PASS_ALL: Szpankowski-Vaccaro Temporal Information Verified`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25856807](https://doi.org/10.5281/zenodo.25856807) |

## Cite

```bibtex
@misc{jung25856806,
  author = {Jung, Henry Chan},
  title = {Log-Convexity Failure in Asymmetric Reversible Markov Temporal Information},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25856807}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
