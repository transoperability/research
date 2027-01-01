# Large-Step Proximal Gradient and Middle-Regime Gradient Descent Rates under the Polyak–Lojasiewicz Inequality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25608742](https://doi.org/10.5281/zenodo.25608742) · [All versions: 10.5281/zenodo.25573157](https://doi.org/10.5281/zenodo.25573157) · [Zenodo record](https://zenodo.org/records/25608742)

**Keywords:** Polyak-Lojasiewicz inequality, proximal gradient descent, gradient descent, worst-case convergence rate, weak convexity, dual cocoercivity, B2AGI, Transoperability, Theory of Transoperability, ToT, Polyak--\Lojasiewicz inequality

## Abstract

We study one-step objective-gap contraction factors for proximal gradient descent (PGD) and gradient descent (GD) under the Polyak–Łojasiewicz (PŁ) inequality in the large-step regimes left open by Cortild and Ketels (arXiv:2612.26582v1, Section 5). Our unconditionally proved results are threefold: (1) for smooth GD (h = 0) in the middle regime γL ∈ (1, 2 − μ/L), the exact one-dimensional worst-case contraction factor is max {(1 − γμ)², (γL − 1)²}, answering the one-dimensional case of Cortild and Ketels’s first open question; (2) for composite F = f + h with L-smooth, m-weakly convex f (0 ≤ m ≤ L) and convex closed proper h, we prove a sharp two-sided interpolation inequality (dual cocoercivity) with simultaneous equality on both quadratic endpoints (L)/(2)|x|^2 and -(m)/(2)|x|^2; and (3) for a candidate middle-regime GD refinement function H(u) in general L, we prove strict concavity on (0, 2L] and derive its exact closed-form constrained maximum over u ∈ [2μ, 2L] together with its exact boundary improvement over Cortild and Ketels’s Theorem 3.1 at u = 2μ. In addition, we propose and analyze a closed-form two-regime candidate PGD bound for s = γL ∈ [1, 2), governed by the switching equation qs² + 2(1 − q)s − 3 = 0 (q = m/L, s_crit(q) ∈ [3/2, √(3)]). We prove its algebraic properties—exact switching equivalence, C⁰ boundary continuity, recovery of Cortild and Ketels’s γL = 1 factor, negative right derivative at s = 1⁺, and exact agreement with Kong, Jiang, and He (arXiv:2411.11628v2) in Regime 2 at the endpoints m ∈ {0, L}—and verify strict dominance across an exact rational grid (441/450 points at m = 0 with 9 ties at s = 3/2, and 657/657 points at m = L). Because the auxiliary proximal model loses convexity when γL > 1, the analytic upper-bound inequality deriving F₁/F₀ ≤ R_(our) in Regimes 1 and 2 (and the general-d validity of F₁/F₀ ≤ H(u)) remain unproved in this version and are explicitly stated as open conjectures rather than theorems. Accompanying Lean 4 files formalize 12 integer-algebra identities with zero sorry, but thm04 and thm05 assume the core inequalities (hI1, hI3) as hypotheses, and the lean compiler was not installed in the packaging environment.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| pl-rates-pgd-gd-reproduction-1.0.1.zip | 192,303 | `973759459d68a5ea12c2b110cdd5d1465093bc76548b26393b87479070a0ba6b` | [Zenodo](https://zenodo.org/records/25608742/files/pl-rates-pgd-gd-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_pl-rates-pgd-gd.pdf](Jung_2026_pl-rates-pgd-gd.pdf) | 156,651 | `f4a16ae2a23519c5661de75f40bd22a2e732b56f1aaf27523401c0a40f8740f4` | [Zenodo](https://zenodo.org/records/25608742/files/Jung_2026_pl-rates-pgd-gd.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `PlRatesPgdGd.lean`: `'PlRatesPgdGd.thm12_concrete_witness_benchmarks' does not depend on any axioms`
- `verify_pl_rates_pgd_gd.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_pl_rates.py` (-ISB, -ISBO): `SUMMARY 14/14 PASS`
- `verify_pl_rates_pgd_gd.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25608742](https://doi.org/10.5281/zenodo.25608742) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25573158](https://doi.org/10.5281/zenodo.25573158) |

## Cite

```bibtex
@misc{jung25573157,
  author = {Jung, Henry Chan},
  title = {Large-Step Proximal Gradient and Middle-Regime Gradient Descent Rates under the Polyak–Lojasiewicz Inequality},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25608742}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
