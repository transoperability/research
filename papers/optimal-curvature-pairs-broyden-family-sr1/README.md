# Optimal Curvature Pairs for Broyden Family, SR1, and Inexact Doubly Exponential BFGS

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25821543](https://doi.org/10.5281/zenodo.25821543) · [All versions: 10.5281/zenodo.25821542](https://doi.org/10.5281/zenodo.25821542) · [Zenodo record](https://zenodo.org/records/25821543)

**Keywords:** quasi-Newton methods, Broyden family, DFP, SR1, BFGS, doubly exponential convergence, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Question: For the quasi-Newton log-determinant framework of Kumada, Marumo, and Takeda (Optimal Curvature Pairs for BFGS: Global Superlinear and Doubly Exponential Convergence, arXiv:2612.45875v1, submitted December 29, 2026, math.OC, MSC 90C25, 65K05), (i) can non-asymptotic doubly exponential convergence hold with inexact eigenpairs (ϵ_(k) > 0), and (ii) what are the optimal curvature pairs for DFP, the full Broyden family, and SR1? Boundary moved: We classify optimal curvature pairs for the entire Broyden family Broy_(ϕ) (including DFP at ϕ = 1, plus algebraic exact-eigenpair inertia breaking outside [0, 1]) and for SR1 (revealing a strict forward-vs-reverse divergence dichotomy), and we prove a matching necessary-and-sufficient characterization of non-asymptotic doubly exponential convergence with inexact eigenpairs (limsup (log (1/ϵ_(k)))^(1/k) ≥ ρ). Decisive argument: A rank-1 determinant lemma pins B₊|_(2 × 2) = G|_(2 × 2) once secant and determinant equations match; shifted-pairing Weyl inequalities separate forward and reverse SR1; an explicit n ≥ 3 quadratic oracle yields a weighted-sum impossibility barrier; and a zero-eigengap matrix-Jensen plus Weyl-interlacing shift lemma with unified radius R(λ) = max (λ_(n), 1) − min (λ₁, 1) establishes sufficiency for strictly positive ϵ_(k) ≤ min {1/4, (αΔ_(k))²}. Limit left: Limited-memory quasi-Newton updates (L-BFGS) remain open, as does converting the algebraic adaptive-ϕ_(k) two-eigenvalue snap into a safeguarded global nonlinear algorithm.

Open question. Open questions. (1) Safeguarded adaptive-ϕ_(k) non-convex Broyden: can a global algorithm convert Theorem 1(c)’s algebraic exact-eigenpair halving into a ⌈n/2⌉-delay doubly exponential rate ρ^(⌈n/2⌉) = ρ^(⌈n/2⌉ − 1) + 1 while handling near-degenerate clusters? (2) Limited-memory L-BFGS (m ≪ n): retained from arXiv:2612.45875v1 Section 9, what is the exact optimal next curvature pair (s_(k + 1), y_(k + 1)) when only m pairs are retained over a fresh scalar base γ_(k)I? (3) Sub-quadratic Krylov …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| optimal-curvature-pairs-broyden-family-sr1-reproduction-1.0.0.zip |  | `3ac73fc8a4c441001ae486e6a01a29728cce75fc07f5e7ee96b834a9821d3042` | [Zenodo](https://zenodo.org/records/25821543/files/optimal-curvature-pairs-broyden-family-sr1-reproduction-1.0.0.zip?download=1) |
| Jung_2026_optimal-curvature-pairs-broyden-family-sr1.pdf |  | `e755c3efb5f8f05a1bf61b996ec585b8830d690f989d533f68ee491ff33a8094` | [Zenodo](https://zenodo.org/records/25821543/files/Jung_2026_optimal-curvature-pairs-broyden-family-sr1.pdf?download=1) |

## Machine check before release

- `verify_optimal_curvature_pairs.py` (-ISB, -ISBO): `SUMMARY checks=6 fails=0 neg_mode=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821543](https://doi.org/10.5281/zenodo.25821543) |

## Cite

```bibtex
@misc{jung25821542,
  author = {Jung, Henry Chan},
  title = {Optimal Curvature Pairs for Broyden Family, SR1, and Inexact Doubly Exponential BFGS},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821543}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
