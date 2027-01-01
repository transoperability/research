# A Proof of the Worst-Case Average-Precision Variance Conjecture via a Quadratic Lyapunov Certificate

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25644126](https://doi.org/10.5281/zenodo.25644126) · [All versions: 10.5281/zenodo.25644125](https://doi.org/10.5281/zenodo.25644125) · [Zenodo record](https://zenodo.org/records/25644126)

**Keywords:** average precision, AUPRC, asymptotic variance, worst-case variance bound, quadratic Lyapunov certificate, Hamilton-Jacobi-Bellman, mixed-top density, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Wenxin Jiang (arXiv:2612.21154v1, December 13, 2026) proved that the worst-case prevalence-scaled variance factor Ψ₁(𝒫) = sup_(P ∈ 𝒫)P(Z = 1) Var_(P)ψ_(P)(S, Z) of Average Precision (AP, or AUPRC) over continuous-score distributions satisfies 0.35374 ≤ Ψ₁(𝒫) ≤ 9/16 = 0.5625 (Theorem 3.3), and conjectured that Ψ₁(𝒫) < 0.40 so that the supremum equals 0.4 to one decimal (Conjecture 3.4). We prove Conjecture 3.4 affirmatively and unconditionally. Starting from the nested-integral reduction of Proposition B.1, an integration-by-parts identity rewrites Jiang’s variance functional as J(r) = W₁ − M² + 2∫₀¹R̄(R̄ − W̄) dq. A rational degree-2 Lyapunov potential B(x, y) then certifies J(r) ≤ 64,799,011/163,072,000 ≈ 0.397364 < 199/500 = 0.398 < 0.40 for every Lebesgue measurable function r: (0, 1) → [0, 1] without discretization or grids. On the lower side, an explicit 4-regime mixed-top density family yields exact elementary closed forms certifying Ψ₁(𝒫) > 0.3873 (with 3-parameter optimum 0.387415…). Together these bounds narrow the uncertainty interval for Ψ₁(𝒫) from width 0.20876 to at most 0.0107 (more than 19.5× narrower), making the planning rule n𝔼Z ≥ 0.40 (z_(α/2)/ε)² of Corollary 3.6 guarantee asymptotic half-width strictly below 0.997 ε unconditionally.

Open question. Open: What is the exact value of Ψ₁(𝒫) inside (0.387415, 0.397364], and does imposing the realizability condition that the odds g(q) = q(1/r(q) − 1) are nondecreasing lower the supremum to ≈ 0.3874 (or prove a strict gap below the unconstrained measurable relaxation, which reaches at least 0.39295)? Start here: Solve the constrained HJB problem numerically on a grid over states (x, y, g) with g nondecreasing, compare its value with 0.387415, and if they agree to four digits, fit and certify a degree-4 polynomial potential using exact rational …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| proof-worst-case-average-precision-variance-reproduction-1.0.0.zip | 132,053 | `29401dcbe00f735d56f5adee3c4d26fa6c4bc7bc9cb4dbf8041b7bc5780ccd9b` | [Zenodo](https://zenodo.org/records/25644126/files/proof-worst-case-average-precision-variance-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_proof-worst-case-average-precision-variance.pdf](Jung_2026_proof-worst-case-average-precision-variance.pdf) | 107,655 | `a8cf68e198035d70a71f9db7195d4e020bb2fb1fbcbbf165d190232a00487ed1` | [Zenodo](https://zenodo.org/records/25644126/files/Jung_2026_proof-worst-case-average-precision-variance.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `ap-variance-conjecture.tex`, `ap_variance_certificate.lean`, `verify_ap_variance.py`, `verify_ap_variance.py.out`, `verify_ap_variance_c99.c`, `verify_ap_variance_c99.out`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ap_variance_certificate.lean`: `'JiangApVariance.thm10_lower_bound_ln31_9_family' depends on axioms: [propext]`
- `verify_ap_variance_c99.c` (-O0, -O3): `FNV1A_64=d0267d7ce358eed1`
- `verify_ap_variance.py` (-ISB, -ISBO): `FNV1A_64=d0267d7ce358eed1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25644126](https://doi.org/10.5281/zenodo.25644126) |

## Cite

```bibtex
@misc{jung25644125,
  author = {Jung, Henry Chan},
  title = {A Proof of the Worst-Case Average-Precision Variance Conjecture via a Quadratic Lyapunov Certificate},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25644126}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
