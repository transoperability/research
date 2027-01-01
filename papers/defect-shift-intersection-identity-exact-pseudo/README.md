# The Defect Shift-Intersection Identity and the Exact Pseudo-Symmetric Embedding-Dimension Trichotomy for One-Step Hole-Burst Ceilings on Positive Syzygy Boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25676544](https://doi.org/10.5281/zenodo.25676544) · [All versions: 10.5281/zenodo.25456675](https://doi.org/10.5281/zenodo.25456675) · [Zenodo record](https://zenodo.org/records/25676544)

**Keywords:** numerical semigroups, pseudo-symmetric numerical semigroups, Apery sets, positive syzygy boxes, Cauchy-Lorentz weight-slice matrices, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a primitive numerical semigroup S(a) = ⟨a₀, …, a_(e − 1)⟩ and a palindromically complete positive syzygy box ℬ_(V), the one-step generator increment V ↦ V + e_(k) creates exactly μ_(a_(k))(δ + a_(k)) Frobenius-shadow holes, where δ = δ(V), governed by the Apéry set A = Ap (S(a), a_(k)). For symmetric numerical semigroups, the Apéry reflection M − A = A reduces μ_(m)(δ + m) to m − r_(m)(|t|), where r_(m)(d) counts step-d arithmetic runs in A and t = δ − g_(F)(a). Here we remove the symmetry hypothesis altogether. First, we prove the Universal Defect Shift-Intersection Identity (), expressing μ_(m)(δ + m) for every primitive numerical semigroup in terms of r_(m)(|t|) and the symmetry-defect set 𝒟_(m)(a) = {z ∈ 𝒟(a): z + m ∈ S(a)}. For pseudo-symmetric numerical semigroups (g_(F)(a) = 2h even, 𝒟_(m)(a) = {h}), this specializes to μ_(m)(δ + m) = m − r_(m)(|t|) + 1_(h + t ∈ A) − 1_(h + m + t ∈ A), introducing an exact ±1 defect correction. Second, we establish the Exact Pseudo-Symmetric Embedding-Dimension Trichotomy () for the minimum one-step drop Δ_(a_(k))(a):= a_(k) − max_(δ ∈ S(a))μ_(a_(k))(δ + a_(k)): (a) Δ_(a_(k))(a) ≥ 1 for e = 3 (sharp on R_(m) = ⟨3, 3m + 2, 6m + 1⟩, and Δ_(a_(k))(a) = 1 forces e = 3); (b) Δ_(a_(k))(a) ≥ 2 for e = 4 (sharp on Q_(m) = ⟨5, 5m + 1, 5m + 2, 5m + 4⟩); and (c) Δ_(a_(k))(a) ≥ 3 for every e ≥ 5, sharp for all e ≥ 5 on the infinite family P_(e) = ⟨e + 1, e + 2, …, 2e − 1, 2e + 1⟩. In particular, the +1 defect bonus at t = +2 on P_(e) refutes the naive linear extrapolation Δ_(a_(k))(a) ≥ e − 2 starting at e = 6. Combining the symmetric case (t(S) = 1, proved in) with the pseudo-symmetric case proved here (t(S) = 2) yields the unified classification Δ_(min)^(irr)(e, t) = min (3, e − t) for all irreducible numerical semigroups. Finally, we construct explicit positive syzygy-box realizations on R_(m), Q_(m), and P_(e) (), proving simultaneous rank-0 Cauchy–Lorentz extinction on all ceiling holes and exact full ℚ-rank on surviving palindromic weights. All finite census checks, finite family instances, and explicit witnesses are independently verified by a standalone exact rational Python script using only fractions.Fraction and integer arithmetic, while the universal theorems rest on the written proofs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_defect-shift-intersection-identity-exact-pseudo.pdf |  | `5dbc7a82097263b100d4bcbac739731494d47915874e39f0db98ea17c12e8116` | [Zenodo](https://zenodo.org/records/25676544/files/Jung_2026_defect-shift-intersection-identity-exact-pseudo.pdf?download=1) |
| defect-shift-intersection-identity-exact-pseudo-reproduction-1.0.4.zip |  | `6e4858e156d099adde4152e497f3ce6fc1c26c98578ee86b846c65843e5fcf58` | [Zenodo](https://zenodo.org/records/25676544/files/defect-shift-intersection-identity-exact-pseudo-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_psymembdrop.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_psymembdrop.py` (-ISB, -ISBO): `ALL 5 SUITES PASSED (0 MISMATCHES, PURE INTEGER/FRACTION).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25676544](https://doi.org/10.5281/zenodo.25676544) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25585440](https://doi.org/10.5281/zenodo.25585440) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25547746](https://doi.org/10.5281/zenodo.25547746) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25516835](https://doi.org/10.5281/zenodo.25516835) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25456676](https://doi.org/10.5281/zenodo.25456676) |

## Cite

```bibtex
@misc{jung25456675,
  author = {Jung, Henry Chan},
  title = {The Defect Shift-Intersection Identity and the Exact Pseudo-Symmetric Embedding-Dimension Trichotomy for One-Step Hole-Burst Ceilings on Positive Syzygy Boxes},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25676544}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
