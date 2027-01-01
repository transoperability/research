# The One-Dimensional List-Estimation Constant: Unique Optimal Quantizers, Certified Values, and the Limit 9/4

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-29 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25751359](https://doi.org/10.5281/zenodo.25751359) · [All versions: 10.5281/zenodo.25626429](https://doi.org/10.5281/zenodo.25626429) · [Zenodo record](https://zenodo.org/records/25751359)

**Keywords:** list estimation, Van Trees inequality, Fisher information, optimal quantization, Schrodinger operator, log-concave density, interval arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let D_(k)(g) = min_(c ∈ ℝ^(k))∫_(ℝ)min_(1 ≤ i ≤ k)(x − c_(i))²g(x) dx be the k-point mean-square quantization error of a probability density g on ℝ, let J(g) = 4 _R ((√(g))')^2 dx be its Fisher information, and let C_(k) = inf {D_(k)(g)J(g): J(g) < ∞}. Merhav (Lower Bounds for List Estimation, arXiv:2612.38721v1, Open Problem 2) asks whether C_(k) > 1/k² for k ≥ 2 and asks for its value. We answer the first question of Open Problem 2 in Merhav’s paper for every k ≥ 2, with the best uniform constant, and determine C_(k) as the square of the unique root of an explicit one-variable equation, with certified values for k ≤ 12 and k²C_(k) → 9/4. Specifically: (i) λ_k = √(C_k) = min_c ∈ R^k λ_1(-d^2/dx^2 + min_i (x - c_i)^2) is attained at k distinct centres, unique up to translation and symmetric, with a unique (up to affine maps) strictly log-concave extremal density; (ii) k^2 C_k > 180 - 80√(5) ≈ 1.11456 for every k ≥ 2 by hand, and k²C_(k) ≥ 4C₂ = 1.392900954815125… for every k ≥ 2 with equality only at k = 2; (iii) C_(k) < 9/(4k²) for every k ≥ 1 and k²C_(k) → 9/4 at rate O(ln k/k); and (iv) λ_(k) is enclosed to within 10⁻³⁰ by integer interval arithmetic for 2 ≤ k ≤ 12. No closed form for C_(k) is claimed.

Open question. Closed form for C_(k). Although Theorem (in the paper) characterises λ_k = √(C_k) as the unique zero of Ψ_(k)(λ) = 0 and Theorem (in the paper) encloses C_(k) to 30 digits in λ_(k) for k ≤ 12, it remains open whether C_(k) (or even C₂) admits a closed form in terms of classical constants or special functions.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| list-estimation-constant-reproduction-1.0.1.zip |  | `ed70aeb612c0b14cea4b3b4a74cf76ce3f9533791fe83a3ef33634d1f87c1b91` | [Zenodo](https://zenodo.org/records/25751359/files/list-estimation-constant-reproduction-1.0.1.zip?download=1) |
| Jung_2026_list-estimation-constant.pdf |  | `06bacb8ea8f878eef7084081f49cdc014af1a902895f74162d6bf371f80fc36e` | [Zenodo](https://zenodo.org/records/25751359/files/Jung_2026_list-estimation-constant.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_listest2.out`, `check_independent_listest2.py`, `list_estimation_constants.lean`, `paper`, `verify_list_estimation_constants.c`, `verify_list_estimation_constants.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `list_estimation_constants.lean`: `'ListEstimationConstants.T16_certified_K0_and_clog_rationals' does not depend on any axioms`
- `verify_list_estimation_constants.c` (-O0, -O3): `SUMMARY|PASS_ALL|60/60|FNV1A_64=0873d46bc50e3055|MUT=NONE`
- `check_independent_listest2.py` (-ISB, -ISBO): `SUMMARY pass=24 total=24`
- `verify_list_estimation_constants.py` (-ISB, -ISBO): `SUMMARY|PASS_ALL|60/60|FNV1A_64=0873d46bc50e3055|MUT=NONE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25751359](https://doi.org/10.5281/zenodo.25751359) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25626430](https://doi.org/10.5281/zenodo.25626430) |

## Cite

```bibtex
@misc{jung25626429,
  author = {Jung, Henry Chan},
  title = {The One-Dimensional List-Estimation Constant: Unique Optimal Quantizers, Certified Values, and the Limit 9/4},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25751359}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
