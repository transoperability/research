# Vector Annihilators and Coupling-Induced Dimension Shifts for Block Upper-Triangular Krylov Spaces

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25288948](https://doi.org/10.5281/zenodo.25288948) · [All versions: 10.5281/zenodo.25288947](https://doi.org/10.5281/zenodo.25288947) · [Zenodo record](https://zenodo.org/records/25288948)

**Keywords:** Krylov spaces, block upper-triangular operators, polynomial modules, vector annihilators, coupling-induced dimension shift, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a direct-sum operator T₁ ⊕ T₂ at v = v₁ ⊕ v₂, the vector annihilator is p_(T, v) = lcm (p₁, p₂) with dim 𝒦(T, v) = deg p₁ + deg p₂ − deg gcd (p₁, p₂). Here we relax the direct-sum assumption to a block upper-triangular coupling T=[smallmatrixT_1 & C\ 0 & T_2smallmatrix] over any field F. We prove the exact factorization p_(T, v) = p₂ ⋅ p_(T₁, ṽ₁) (), where p₂ = p_(T₂, v₂) and ṽ₁ = p₂(T₁)v₁ + Δ_(p₂)(T₁, T₂; C)v₂ is the coupled residual produced by the Fréchet derivative polynomial action Δ_(p₂). This yields the tight bounds deg p₂ ≤ dim 𝒦(T, v) ≤ deg p₂ + deg m_(T₁) and classifies three regimes (): direct-sum recovery when C = 0, super-lcm expansion (even from v₁ = 0), and sub-lcm cancellation down to deg p₂ when Δ_(p₂)(T₁, T₂; C)v₂ = −p₂(T₁)v₁. We further establish the bottom-up recurrence P_(i − 1) = P_(i) ⋅ p_(T_(i − 1), (P_(i)(T)v)_(i − 1)) for k-block upper-triangular operators and the coupled residue-orbit count q^(dim 𝒦(T, v)) over 𝔽_(q) (). Pure-integer 𝔽₂ bitmask verification confirms all 1, 024 two-block systems (256 direct-sum recoveries, 265 super-lcm expansions, 105 sub-lcm cancellations), 144 three-block 6 × 6 systems, 16 orbit-cardinality checks, and 2 explicit negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| vector-annihilators-coupling-induced-dimension-shifts-reproduction-1.0.0.zip |  | `263b21b55e38990520642a4d36e38d5270cec91de8d14007418239fd168d7db9` | [Zenodo](https://zenodo.org/records/25288948/files/vector-annihilators-coupling-induced-dimension-shifts-reproduction-1.0.0.zip?download=1) |
| Jung_2026_vector-annihilators-coupling-induced-dimension-shifts.pdf |  | `ace1d6d68e15cc0cefe3cbd979925eed2cfe270d46531a1198ebe594a3508dfa` | [Zenodo](https://zenodo.org/records/25288948/files/Jung_2026_vector-annihilators-coupling-induced-dimension-shifts.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_triangular_krylov.py` (-ISB, -ISBO): `TRI_KRYLOV_PASS systems_2x2=1024 direct_sum=256 super_lcm=265 zero_v1_exp=122 sub_lcm=105 k3_checks=144 compat_checks=16`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25288948](https://doi.org/10.5281/zenodo.25288948) |

## Cite

```bibtex
@misc{jung25288947,
  author = {Jung, Henry Chan},
  title = {Vector Annihilators and Coupling-Induced Dimension Shifts for Block Upper-Triangular Krylov Spaces},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25288948}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
