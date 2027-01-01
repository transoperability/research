# A Proof of the Worst-Case Average-Precision Variance Conjecture via a Quadratic Lyapunov Certificate

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-30 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25783273](https://doi.org/10.5281/zenodo.25783273) · [All versions: 10.5281/zenodo.25644125](https://doi.org/10.5281/zenodo.25644125) · [Zenodo record](https://zenodo.org/records/25783273)

**Keywords:** average precision, AUPRC, asymptotic variance, worst-case variance bound, quadratic Lyapunov certificate, Hamilton-Jacobi-Bellman, mixed-top density, B2AGI, Transoperability, Theory of Transoperability, ToT, Hamilton--Jacobi--Bellman

## Abstract

Wenxin Jiang (arXiv:2612.21154v1, Dec. 13, 2026) proved that the worst-case prevalence-scaled variance factor Ψ₁(𝒫) = sup_(P ∈ 𝒫)P(Z = 1) Var_(P)ψ_(P)(S, Z) of Average Precision (AP, or AUPRC) over continuous-score distributions satisfies 0.35374 ≤ Ψ₁(𝒫) ≤ 9/16 = 0.5625 (Theorem 3.3), and conjectured that Ψ₁(𝒫) < 0.40, so that the supremum equals 0.4 to one decimal (Conjecture 3.4). We prove Conjecture 3.4 affirmatively and unconditionally. Starting from the nested-integral reduction of Proposition B.1, an integration-by-parts identity rewrites Jiang’s variance functional as J(r) = W₁ − M² + 2∫₀¹R̄(R̄ − W̄) dq. A rational degree-2 Lyapunov potential B(x, y) then certifies J(r) ≤ 64,799,011/163,072,000 ≈ 0.397364 < 199/500 = 0.398 < 0.40 for every Lebesgue measurable function r: (0, 1) → [0, 1] without discretization or grids. On the lower side, an explicit 4-regime mixed-top density family yields exact elementary closed forms certifying Ψ₁(𝒫) > 0.3874149 (within 10⁻⁶ of the 4-regime family numerical optimum 0.3874152622…; the optimum itself is numerical, not certified). Together these bounds narrow the uncertainty interval for Ψ₁(𝒫) from width 0.20876 to at most 0.00995 (more than 20.9× narrower), making the planning rule n𝔼Z ≥ 0.40 (z_(α/2)/ε)² of Corollary 3.6 guarantee asymptotic half-width strictly below 0.997 ε unconditionally.

Open question. Open: What is the exact value of Ψ₁(𝒫) inside the certified interval (0.3874149, 0.397365] (where 0.3874152622… is a numerical 4-regime family optimum, not certified), and does imposing the realizability condition that the odds g(q) = q(1/r(q) − 1) are nondecreasing lower the supremum to ≈ 0.3874 (or prove a strict gap below the unconstrained measurable relaxation, which lies in [0.393496, 0.397365] via the explicit three-regime witness of Section 3)? Start here: Solve the constrained HJB problem numerically on a grid over states (x, y, g) with g nondecreasing, compare its value with 0.3874152622, and if they agree to four digits, fit and certify a degree-4 polynomial potential using exact …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_proof-worst-case-average-precision-variance.pdf |  | `56aab43788fa06a13673b005a49d34ec802bd74829bdf728b613b5b866dd492a` | [Zenodo](https://zenodo.org/records/25783273/files/Jung_2026_proof-worst-case-average-precision-variance.pdf?download=1) |
| proof-worst-case-average-precision-variance-reproduction-1.0.8.zip |  | `4794fc3e19dd69ea4289952f120e82944c787eff3564395610ce5145be32b0dd` | [Zenodo](https://zenodo.org/records/25783273/files/proof-worst-case-average-precision-variance-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `ap-variance-conjecture.tex`, `ap_variance_certificate.lean`, `verify_ap_variance.py`, `verify_ap_variance.py.out`, `verify_ap_variance_c99.c`, `verify_ap_variance_c99.out`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ap_variance_certificate.lean`: `'JiangApVariance.thm10_lower_bound_ln31_9_family' depends on axioms: [propext]`
- `verify_ap_variance_c99.c` (-O0, -O3): `FNV1A_64=d0267d7ce358eed1`
- `verify_ap_variance.py` (-ISB, -ISBO): `FNV1A_64=d0267d7ce358eed1`
- `verify_lower_bounds.py` (-ISB, -ISBO): `BERN_[68/100,73/100]_W6=19260673310144`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-30 | [10.5281/zenodo.25783273](https://doi.org/10.5281/zenodo.25783273) |
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25779107](https://doi.org/10.5281/zenodo.25779107) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25777817](https://doi.org/10.5281/zenodo.25777817) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25775391](https://doi.org/10.5281/zenodo.25775391) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25771814](https://doi.org/10.5281/zenodo.25771814) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25722671](https://doi.org/10.5281/zenodo.25722671) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25671395](https://doi.org/10.5281/zenodo.25671395) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25644126](https://doi.org/10.5281/zenodo.25644126) |

## Cite

```bibtex
@misc{jung25644125,
  author = {Jung, Henry Chan},
  title = {A Proof of the Worst-Case Average-Precision Variance Conjecture via a Quadratic Lyapunov Certificate},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25783273}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
