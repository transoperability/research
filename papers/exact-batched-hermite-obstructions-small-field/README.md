# Exact Batched Hermite Obstructions, Small-Field Collapse, and Zero-Divisor Ring Thresholds for Polynomial Quotient Checks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25622277](https://doi.org/10.5281/zenodo.25622277) · [All versions: 10.5281/zenodo.25289027](https://doi.org/10.5281/zenodo.25289027) · [Zenodo record](https://zenodo.org/records/25622277)

**Keywords:** Polynomial commitments, BDFG batching, Hermite interpolation, Hasse derivatives, Zero divisors, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Single-polynomial quotient checks over a base field guarantee that any dishonest evaluation claim leaves a nonzero remainder modulo the vanishing polynomial, even with Hasse-derivative multiplicities in small characteristic. Two natural extensions arise when relaxing those baseline assumptions: (i) batching L ≥ 2 polynomials P₁, …, P_(L) across heterogeneous multiplicity subsets S_(ℓ) ≼ S via a random challenge γ ∈ F, as in Boneh–Drake–Fisch–Gabizon (BDFG) multipoint opening, and (ii) replacing the field F by a commutative ring R = ℤ/nℤ with zero divisors. We prove an exact characteristic-free batched obstruction identity showing that (F_γ^claim - Z_SQ) Z_S = ∑_=1^L γ^-1 C_(R_ - R_) for every candidate quotient Q̃. While at most L − 1 challenges γ ∈ F can cancel dishonesty, this bound is sharp whenever |F| ≥ L − 1 and the sets S_(ℓ) share a point (L = 3 over 𝔽₁₀₁ with exact false acceptances at γ ∈ {7, 19}) and collapses completely once L ≥ q + 1 over 𝔽_(q) when S₂ and S_(q + 1) share a point (producing 5/5 forged challenges at L = 6 over 𝔽₅ via γ⁵ − γ). For general heterogeneous configurations we give the exact least-common-multiple degree criterion governing attainment. Over ℤ/nℤ, we prove a sharp unit-difference dichotomy: coprime differences preserve the honest-case batched obstruction identity and the existence and uniqueness of each Hermite interpolant R_(ℓ) and quotient Q_(ℓ), whereas for composite n and L ≥ 2 with some deg Z_(S_(ℓ)) ≥ 1 (ℓ ≥ 2) the (L − 1)-challenge soundness bound does not transfer to all of R; it is restored when challenges are drawn from a subset with unit pairwise differences (such as {0, 1, …, p − 1} for the smallest prime divisor p of n). Any zero-divisor difference g = gcd (z₂ − z₁, n) > 1 produces exactly g distinct degree- < 2 polynomials vanishing on {z₁, z₂} (g − 1 false-positive interpolants not divisible by V). A pure-integer verifier replays all 5,824 baseline cases, 10 batched Hasse-Hermite cases, exact cancellation and 𝔽₅ collapse witnesses, ℤ/15ℤ kernel counts, the 5γ ring counterexample, and all heterogeneous-configuration scope checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-batched-hermite-obstructions-small-field.pdf](Jung_2026_exact-batched-hermite-obstructions-small-field.pdf) | 140,600 | `b048f620c2d32c05caa176a8ff6f837b4f994c689e3327f37e6446a0653d1dd7` | [Zenodo](https://zenodo.org/records/25622277/files/Jung_2026_exact-batched-hermite-obstructions-small-field.pdf?download=1) |
| exact-batched-hermite-obstructions-small-field-reproduction-1.0.3.zip | 154,633 | `6ff09190c45232b89a517799954665e8bfffac9adc40dfb1e5b3fbff46a0150e` | [Zenodo](https://zenodo.org/records/25622277/files/exact-batched-hermite-obstructions-small-field-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `BATCHED_HERMITE_PASS baseline_distinct=5824 batched_cases=10 cancel_101=[7, 19] f5_total_collapse=5/5 ring_z15_kernels=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25622277](https://doi.org/10.5281/zenodo.25622277) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25615288](https://doi.org/10.5281/zenodo.25615288) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547295](https://doi.org/10.5281/zenodo.25547295) |
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25289028](https://doi.org/10.5281/zenodo.25289028) |

## Cite

```bibtex
@misc{jung25289027,
  author = {Jung, Henry Chan},
  title = {Exact Batched Hermite Obstructions, Small-Field Collapse, and Zero-Divisor Ring Thresholds for Polynomial Quotient Checks},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25622277}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
