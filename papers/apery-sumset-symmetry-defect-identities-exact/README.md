# Apéry-Sumset Symmetry-Defect Identities, Exact Characterization of Symmetric and Pseudo-Symmetric Numerical Semigroups, and the Realizable One-Step Hole-Burst Ceiling on Positive Syzygy Boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25678148](https://doi.org/10.5281/zenodo.25678148) · [All versions: 10.5281/zenodo.25454904](https://doi.org/10.5281/zenodo.25454904) · [Zenodo record](https://zenodo.org/records/25678148)

**Keywords:** numerical semigroups, Apery set, symmetric semigroup, pseudo-symmetric semigroup, almost symmetric semigroup, syzygy box, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When a palindromically complete positive syzygy box B(V) over a numerical semigroup S(a) = ⟨a₀, …, a_(s − 1)⟩ (s ≥ 2) is enlarged by a single coordinate V ↦ V + e_(k), we prove by an elementary self-contained argument that the exact set of newly born holes is governed by the Apéry-sumset multiplicity μ_(a_(k))(D):= |{(w, u) ∈ Ap(a, a_(k))²: w + u = D}| evaluated at D = δ(V) + a_(k). We establish an exact structural bridge between μ_(m)(g_(F)(a) + m) and the symmetry-defect gap set 𝒟(a):= {z ∈ ℤ S(a): g_(F)(a) − z ∉ S(a)} (of cardinality 2g(a) − g_(F)(a) − 1, where g(a) is the genus and g_(F)(a) the Frobenius number). First, for every m ∈ S(a) {0}, we prove the exact identity μ_(m)(g_(F)(a) + m) = m − |𝒟_(m)(a)|, where 𝒟_(m)(a):= {z ∈ 𝒟(a): z + m ∈ S(a)} (which reads off the genus g(a) in a single evaluation for any m > g_(F)(a)), together with the exact pseudo-Frobenius intersection _k=0^s-1D_a_k(a)=PF(S(a))∖_F(a), yielding the universal type-defect sandwich t(a) − 1 ≤ a_(k) − μ_(a_(k))(g_(F)(a) + a_(k)) ≤ 2g(a) − g_(F)(a) − 1. Second, we express classical symmetry and pseudo-symmetry characterizations purely through Apéry-sumset multiplicities: S(a) is symmetric if and only if μ_(a_(k))(g_(F)(a) + a_(k)) = a_(k) for any single coordinate k, whereas S(a) is pseudo-symmetric if and only if μ_(a_(k))(g_(F)(a) + a_(k)) = a_(k) − 1 for every minimal generator k (with the sharp single-coordinate counterexample a = (5, 6, 7), where μ₇(16) = 6 = 7 − 1 despite |𝒟(a)| = 2); moreover, every almost symmetric semigroup attains the lower bound a_(k) − μ_(a_(k))(g_(F)(a) + a_(k)) = t(a) − 1 in all coordinates. Third, we prove that on positive syzygy boxes the unrestricted symmetric peak μ_(a_(k))(g_(F)(a) + a_(k)) = a_(k) is strictly forbidden because δ(V) ∈ S(a) whereas g_(F)(a) ∉ S(a), imposing the universal realizable ceiling |ℋ_(V + e_(k))(a)| ≤ a_(k) − 1. This ceiling is attained in both coordinates for every coprime 2-generator semigroup via V = (1, a₀) and V = (a₁, 1), and also on 3-generator semigroups such as (3, 5, 7), (4, 7, 9), and (5, 7, 9), where each newly born hole has empty witness fiber in B(V + e_(k)), while every surviving palindromic weight admits a positive witness whose row-scaled Cauchy matrix has full rank s. We also prove a strict global separation between semigroup-span maxima and complete-box maxima at a = (6, 7, 9, 10). All results are certified by a standalone pure-Python verifier using only integer and exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| apery-sumset-symmetry-defect-identities-exact-reproduction-1.0.3.zip |  | `17e3231636145c479cfc6c57cd360a0f6acfd35f9367a6450863ebdc1d860235` | [Zenodo](https://zenodo.org/records/25678148/files/apery-sumset-symmetry-defect-identities-exact-reproduction-1.0.3.zip?download=1) |
| Jung_2026_apery-sumset-symmetry-defect-identities-exact.pdf |  | `802052d096877bdf5fbe5330ce9c28d3e676b4b0a3dab008ac51e1916b6a9400` | [Zenodo](https://zenodo.org/records/25678148/files/Jung_2026_apery-sumset-symmetry-defect-identities-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_symholeburst.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_symholeburst.py` (-ISB, -ISBO): `ALL 5 SUITES PASSED (0 MISMATCHES, PURE INTEGER/FRACTION).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25678148](https://doi.org/10.5281/zenodo.25678148) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25635433](https://doi.org/10.5281/zenodo.25635433) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25515765](https://doi.org/10.5281/zenodo.25515765) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25454905](https://doi.org/10.5281/zenodo.25454905) |

## Cite

```bibtex
@misc{jung25454904,
  author = {Jung, Henry Chan},
  title = {Apéry-Sumset Symmetry-Defect Identities, Exact Characterization of Symmetric and Pseudo-Symmetric Numerical Semigroups, and the Realizable One-Step Hole-Burst Ceiling on Positive Syzygy Boxes},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25678148}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
