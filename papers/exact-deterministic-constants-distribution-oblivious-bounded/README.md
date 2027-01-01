# Exact Deterministic Constants for Distribution-Oblivious Bounded-Cost Minimization Prophet Inequalities

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25827080](https://doi.org/10.5281/zenodo.25827080) · [All versions: 10.5281/zenodo.25827079](https://doi.org/10.5281/zenodo.25827079) · [Zenodo record](https://zenodo.org/records/25827080)

**Keywords:** prophet inequality, bounded cost minimization, distribution-oblivious algorithm, competitive ratio, multi-threshold policy, exact asymptotic constant, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve the open question raised by Tianxing Yu (arXiv:2612.41760v1) for the b-bounded i.i.d. cost-minimization prophet inequality with X₁, …, X_(n) ∼ F supported on [1, b], n ≥ 2, b > 1, and r:= 1 − 1/n. Writing M(n, b):= b^(r^(n))/(min {n, 1 + ln b})^(1 − r^(n)), we prove three results: (1) for every integer n ≥ 2, the optimal deterministic distribution-oblivious competitive ratio satisfies lim_(b → ∞)ρ_(obl)(n, b)/b^(r^(n)) = D_(n) for an explicit constant D_(n) over all monotone and non-monotone multi-threshold rules (recovering D₂ = 1/2); (2) Yu’s distribution-aware constant simplifies identically to C_(n) = (r^(n − 1)/n)^(1 − r^(n)), yielding the bounded deterministic separation limit lim_(n → ∞)D_(n)/C_(n) = exp ((Ei(1) − γ)/e) ≈ 1.6238974724; and (3) a finite universal constant K_(obl) < ∞ independent of (n, b) satisfies (1)/(8)M(n,b)≤^*(n,b)≤_obl^rand(n,b)≤_obl(n,b)≤ K_oblM(n,b) for all n ≥ 2 and b > 1, separating the analytic existence of K_(obl) from finite-grid numerical evaluation. All finite algebraic identities and rational Taylor brackets are checked by exact integer arithmetic in verify_oblivious_prophet.py.

Open question. Open refinements. (1) Randomized oblivious fixed-n constant: Determine the exact large-b limit D_(n)^(rand) ∈ [C_(n), D_(n)] for randomized distribution-oblivious algorithms (even at n = 2, where D_2^rand∈[(1)/(2√(2)),(1)/(2)]). (2) Optimal universal constant K_(obl): Narrow the gap between our analytic three-zone constant (evaluated at 45.47 on the test grid), Yu’s aware constant 28, and the adversarial worst-case ratio (≤ 2.24).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-deterministic-constants-distribution-oblivious-bounded-reproduction-1.0.0.zip |  | `081a11ca40244edc25a0894ee4abf170abd24de859e37870541b9a09f9daa53c` | [Zenodo](https://zenodo.org/records/25827080/files/exact-deterministic-constants-distribution-oblivious-bounded-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-deterministic-constants-distribution-oblivious-bounded.pdf |  | `56a477e497ac39efe9080b15521b09d325b217de60c37e338283f9bc5f36a1a2` | [Zenodo](https://zenodo.org/records/25827080/files/Jung_2026_exact-deterministic-constants-distribution-oblivious-bounded.pdf?download=1) |

## Machine check before release

- `verify_oblivious_prophet.py` (-ISB, -ISBO): `C12_LIM_SEP_LO=18583269259049868 HI=74842755969518258`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25827080](https://doi.org/10.5281/zenodo.25827080) |

## Cite

```bibtex
@misc{jung25827079,
  author = {Jung, Henry Chan},
  title = {Exact Deterministic Constants for Distribution-Oblivious Bounded-Cost Minimization Prophet Inequalities},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25827080}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
