# Exact Algebraic Structure of the Predicted Kagome Ashkin–Teller Equal-Distance Boundaries

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25614989](https://doi.org/10.5281/zenodo.25614989) · [All versions: 10.5281/zenodo.25580518](https://doi.org/10.5281/zenodo.25580518) · [Zenodo record](https://zenodo.org/records/25614989)

**Keywords:** kagome lattice, Ashkin-Teller model, Kramers-Wannier duality, exact algebraic closure, sum-of-squares certificate, minimal polynomial, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Peng, Yin, Hung, Jin, and Ji (arXiv:2612.07099v1, 2026) derived three equal-distance phase-boundary equations—their Eq. (18)—for the isotropic kagome Ashkin–Teller model from categorical data in the variables x = e^(4J) and y = e^(4K). Because that categorical construction is itself an approximation (for the Potts case in their Eq. (17), the corresponding Wu polynomial is known to deviate from numerical estimates at order 10⁻⁴–10⁻⁵), Eq. (18) defines a predicted equal-distance boundary rather than an exact critical manifold. Here we establish the exact algebraic closure of those predicted boundaries, which we found not stated in the source paper. First, eliminating y along the 𝒜₀–𝒜₁ branch yields two cleared numerators G₀₂(x) and G₁₂(x) obeying the exact proportionality 3G₀₂(x) = 2G₁₂(x), proving that all three predicted branches meet at a single triple point (x_(tp), y_(tp)). Second, their common monic factor P_norm(x) = A(x) + B(x)√(3) is irreducible of degree 6 over Q(√(3)), with monic irreducible degree-12 integer norm M₁₂(x) = A(x)² − 3B(x)² ∈ ℤ[x]; all six Taylor derivatives of P_(norm) are strictly positive at x = 5/2, isolating a unique physical real root in (2.6163039563, 2.6163039564) with y_(tp) ∈ (4.74881586, 4.74881587). Third, the discriminant of the quadratic 𝒜₀–𝒜₂ branch obeys a global integer sum-of-squares certificate proving strict positivity for all x ≥ 0. Fourth, we verify the exact Kramers–Wannier duality linking the predicted triangular (Eq. (12)) and honeycomb (Eq. (14)) boundaries, identify a shared normalized K-shift profile U(x) = 2(x + 1)/(x² + 3) linking the triangular 𝒜₁–𝒜₂ and kagome 𝒜₀–𝒜₁ curves, prove the strict triple-point ordering x_(tp) < x_(P4) < y_(tp) across all three lattices, and document the slope discontinuity (kink) at the triple point. All algebraic identities, rational brackets, and sum-of-squares inequalities are cross-checked by a pure-standard-library rational Python script (52/52 checks) and paired with integer-cleared Lean 4 certificates (KagomeAT.lean; upstream compile reported, not re-run in this revision).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-algebraic-structure-predicted-kagome-ashkin.pdf |  | `c41eb9bef2d689cd371889a43815ab437993fbfa5b10c362ecef8667c5ac98f1` | [Zenodo](https://zenodo.org/records/25614989/files/Jung_2026_exact-algebraic-structure-predicted-kagome-ashkin.pdf?download=1) |
| exact-algebraic-structure-predicted-kagome-ashkin-reproduction-1.0.1.zip |  | `6a928c407cc630f4fca2235b6791154df027c81e1720ef6c6909a05d92f43101` | [Zenodo](https://zenodo.org/records/25614989/files/exact-algebraic-structure-predicted-kagome-ashkin-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `KagomeAT.lean`: `'KagomeAT.thm5_universal_triple_point_ordering' does not depend on any axioms`
- `tp16.py` (-IB, -IBO): `J=K root of 0-2 (x>1): [3.155842236513638]`
- `verify_kagome_at.py` (-IB, -IBO): `SUMMARY | STATUS=ALL_PASS | PASSED=52 | FAILED=0 | MUTATE_ID=0 | NEGATIVE=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25614989](https://doi.org/10.5281/zenodo.25614989) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25580519](https://doi.org/10.5281/zenodo.25580519) |

## Cite

```bibtex
@misc{jung25580518,
  author = {Jung, Henry Chan},
  title = {Exact Algebraic Structure of the Predicted Kagome Ashkin–Teller Equal-Distance Boundaries},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25614989}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
