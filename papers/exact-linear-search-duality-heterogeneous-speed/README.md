# Exact Linear Search Duality, Heterogeneous-Speed Thresholds, and Matrix-Semigroup Mode-Locking

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25825633](https://doi.org/10.5281/zenodo.25825633) · [All versions: 10.5281/zenodo.25825632](https://doi.org/10.5281/zenodo.25825632) · [Zenodo record](https://zenodo.org/records/25825633)

**Keywords:** linear search, mobile target, crash-faulty robots, heterogeneous speeds, competitive ratio, matrix-semigroup mode-locking, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Evangelos Kranakis’s Searching for a Mobile Target on a Line with Crash-Faulty Robots (arXiv:2612.45396v1, December 29, 2026; cs.DS, cs.DC; bibliographic metadata and equation references drawn from the retrieved e-print TeX source), we prove four theorems governing crash-faulty mobile-target search. First, for k_(z) ≥ 1 unit-speed robots required to intercept a target of speed v ∈ [0, 1) with asymmetric multiplicities (s₊, s₋) on the positive and negative rays, we establish zero-gap duality between an asymmetric two-sided Young potential lower bound and a proportional two-ray cone schedule. Second, for heterogeneous speeds v₁ ≥ ⋯ ≥ v_(k) > v ≥ 0, we determine exact competitive ratios for all fault-free (f = 0), full-redundancy (k = f + 1), and two-speed permanent-slow (μ_(L)(C^(*)) ≤ 1) teams; the general unequal-speed all-zigzag regime with μ_(r)(C^(*)) > 1 for multiple distinct speeds is explicitly outside our closed-form claims. Third, we prove a universal heterogeneous ray-capacity lower bound valid for every speed profile, separating all boundary cases of the individual load ratio μ_(r)(C) and establishing strict monotonicity of G_(r)(z) = q_(r)^(z)(1 + z)^(1 + z)/z^(z) on (0, ∞). Fourth, for unequal speeds α = v₁/v₂ > 1 at v = 0, we show exact rational mode-locking of alternating round-robin [0, 1] at α = 11/10 (C = 65/11), strict suboptimality of [0, 1] relative to [0, 0, 1] at α = 3/2, and certified strict looseness of the Kupavskii–Welzl multiplicative potential (C_(pot)^(*) < 496/100 < 497/100 < C_(true) ≤ 499/100). All exact rational identities, brackets, and relaxed integer Pareto collapses are independently certified by zero-dependency Python, ISO C99, and pure Init Lean 4.35.0 companions.

Open question. All algebraic duality identities, rational brackets, plateau checks, mode-locking fixed points, and floored Pareto collapses are verified with zero external dependencies by verify_kranakis_heterogeneous_asymmetric_search.py (pure integer, identical output under -I -B and -I -B -O, exit code 0, stdout SHA-256 079acce9b06034038fc95c549a10cfc2f54511b0cdf7f6ca5f546bf162fe2add), alongside companion ISO C99 and pure Init Lean 4.35.0 (thm01–thm20) verifiers. Two questions remain open for future study: …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-linear-search-duality-heterogeneous-speed.pdf |  | `114b6bee3efedd8aa59f553efcf3cfcd462887f5b05faa77750bed4f17efcef3` | [Zenodo](https://zenodo.org/records/25825633/files/Jung_2026_exact-linear-search-duality-heterogeneous-speed.pdf?download=1) |
| exact-linear-search-duality-heterogeneous-speed-reproduction-1.0.0.zip |  | `8f0b6ccad90f8a99357eeecb0bc2c4f3af95a7f6b2d6a13cef4114e25757f0c7` | [Zenodo](https://zenodo.org/records/25825633/files/exact-linear-search-duality-heterogeneous-speed-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_kranakis_heterogeneous_asymmetric_search.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_kranakis_heterogeneous_asymmetric_search.lean`: `'thm20_rigorous_pareto_death_497_100' does not depend on any axioms`
- `verify_kranakis_heterogeneous_asymmetric_search.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25825633](https://doi.org/10.5281/zenodo.25825633) |

## Cite

```bibtex
@misc{jung25825632,
  author = {Jung, Henry Chan},
  title = {Exact Linear Search Duality, Heterogeneous-Speed Thresholds, and Matrix-Semigroup Mode-Locking},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25825633}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
