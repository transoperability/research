# The First Invariant Eigenvalue of a Sphere Under Symmetric, Alternating, and Classical Weyl Groups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25641868](https://doi.org/10.5281/zenodo.25641868) · [All versions: 10.5281/zenodo.25641867](https://doi.org/10.5281/zenodo.25641867) · [Zenodo record](https://zenodo.org/records/25641868)

**Keywords:** invariant spherical eigenvalue, alternating groups, symmetric groups, classical Weyl groups, spherical designs, harmonic polynomials, involution quartics, exact arithmetic verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The icosahedron: its rotation group has no non-radial invariant below degree 6. How often does this happen among alternating groups? Once. Let a finite group G act orthogonally on ℝ^(n) with n ≥ 3, and let λ₁^(G)(S^(n − 1)) = κ(κ + n − 2) be the first positive G-invariant eigenvalue of the unit sphere S^(n − 1), where κ is the least degree of a nonzero G-invariant harmonic polynomial. Building directly on the involution-quartic method of Mendes and Tran (arXiv:2612.39568v1), who proved the bound λ₁^(S_(d))(S^(n − 1)) ≤ 4(n + 2) for all symmetric groups S_(d) with d ≥ 10, we prove the same sharp bound λ₁^(G)(S^(n − 1)) ≤ 4(n + 2) (equivalently, κ ≤ 4) for: (1) every alternating group A_(d) (d ≥ 1) and every orthogonal action on ℝ^(n) (n ≥ 3) with exactly one exception, the two icosahedral representations of A₅ on ℝ³, where κ = 6 and λ₁ = 42; (2) all remaining symmetric groups S_(d) (d ≤ 9); and (3) all classical Weyl groups B_(d) and D_(d) (d ≥ 1). Moreover, the bound 4(n + 2) is attained for S_(d) (d ≥ 4), A_(d) (d ≥ 6), B_(d) (d ≥ 3), and D_(d) (d ≥ 3). As a corollary of Bannai’s theorem (t₂ ≤ 2t₁ + 1), every single orbit of any of these groups in ℝ^(n) (n ≥ 3) is at most a spherical 7-design outside the A₅ exception (and at most an 11-design for the exception); this is an upper bound and sharpness is not claimed. All finite-range checks are verified by an exact rational/integer script (scripts/independent_check.py), while the accompanying Lean 4 file (lean/ArithmeticLemmas.lean) covers only the integer identities and inequalities used in the all-d proofs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| first-invariant-eigenvalue-sphere-under-symmetric-reproduction-1.0.0.zip | 148,652 | `92c09739c13b6f29546b7ebf7e713b6b244221e1d8d3921d377fcc8a172745fb` | [Zenodo](https://zenodo.org/records/25641868/files/first-invariant-eigenvalue-sphere-under-symmetric-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_first-invariant-eigenvalue-sphere-under-symmetric.pdf](Jung_2026_first-invariant-eigenvalue-sphere-under-symmetric.pdf) | 125,383 | `16434c2d81d1c4ea850b184948aef22ae5893e1949fecd2e0eb2c45005ed1206` | [Zenodo](https://zenodo.org/records/25641868/files/Jung_2026_first-invariant-eigenvalue-sphere-under-symmetric.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ArithmeticLemmas.lean`: `'InvariantDegree.T12_numerical_comparisons' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `independent_check.py` (-ISB, -ISBO): `ALL CHECKS PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25641868](https://doi.org/10.5281/zenodo.25641868) |

## Cite

```bibtex
@misc{jung25641867,
  author = {Jung, Henry Chan},
  title = {The First Invariant Eigenvalue of a Sphere Under Symmetric, Alternating, and Classical Weyl Groups},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25641868}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
