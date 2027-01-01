# Multiplicity-bounded complementation duality, multi-branch reduction, and primorial ceiling rescues in unitary practical numbers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25312537](https://doi.org/10.5281/zenodo.25312537) · [All versions: 10.5281/zenodo.25312536](https://doi.org/10.5281/zenodo.25312536) · [Zenodo record](https://zenodo.org/records/25312537)

**Keywords:** practical numbers, unitary divisors, bounded multiplicity, complementation duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on the unitary-practical framework of doi:10.5281/zenodo.24750817 (v1.0.1: doi:10.5281/zenodo.24981568) and its c = 1 sub-greedy duality, we remove three remaining structural restrictions: (1) the c = 1 cap on complementation duality and triangular deficit bounds, (2) the 1-unitary-practicality hypothesis on the base m, and (3) the upper-half restriction q > (c)/(2)σ^*(m) on exact reduction. First, for any finite c ≥ 1, any c-unitary practical integer m ≥ 2, and any coprime prime power q in (c)/(2)σ^*(m) < q ≤ cσ^*(m)+1, we prove c-bounded complementation duality ℓ_(c)^(*)(m; cσ^(*)(m) − u) = c 2^(ω(m)) − L_(c)^(*)(m; u), an exact two-branch reduction for ℓ_(c)^(*)(qm; x), and the exact c-triangular deficit lower bound f_c^*(qm) ≥ f_c^*(m) + c 2^ω(m) - (√(c^2+8cΔ_c)-c)/2 where Δ_(c):= 1 + cσ^(*)(m) − q, via the exact minimum-sum identity S_min(r,c) = (r(r+c)+s(c-s))/(2c) (r = kc + s, 0 ≤ s < c). At Δ_(c) = 0, this yields the exact c-greedy ceiling identity f_(c)^(*)(qm) = f_(c)^(*)(m) + c 2^(ω(m)) even when m is not 1-unitary practical (e.g. m = 12, c = 2, q = 41, giving f₂^(*)(492) = 11). Second, along primorials m₃ = 30 and m₄ = 210, the c-greedy ceilings 1 + 2σ^(*)(30) = 145 = 5 ⋅ 29, 1 + 3σ^(*)(30) = 217 = 7 ⋅ 31, and 1 + 3σ^(*)(210) = 1729 = 7 ⋅ 13 ⋅ 19 are all blocked by compositeness or non-coprimality, yet our sub-greedy theorem rescues all three with exact equality: f₂^(*)(30 ⋅ 139) = 16, f₃^(*)(30 ⋅ 211) = 24, and f₃^(*)(210 ⋅ 1723) = 49. Third, for all 1 ≤ q ≤ cσ^(*)(m) + 1, we prove the exact (K + 1)-branch reduction ℓ_(c)^(*)(qm; qa + b) = min_(0 ≤ t ≤ min (a, ⌊(cσ^(*)(m) − b)/q⌋))(ℓ_(c)^(*)(m; a − t) + ℓ_(c)^(*)(m; b + tq)), resolving sub-half regimes such as (m, c, q) = (30, 1, 19) at x = 45, where two branches yield 3 while t = 2 achieves ℓ₁^(*)(570; 45) = 2.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multiplicity-bounded-complementation-duality-multi-branch-reproduction-1.0.0.zip | 103,250 | `68ca3aacb830ba740127192b140470dd63efad178d1c60eef57e9acafc394ffd` | [Zenodo](https://zenodo.org/records/25312537/files/multiplicity-bounded-complementation-duality-multi-branch-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_multiplicity-bounded-complementation-duality-multi-branch.pdf](Jung_2026_multiplicity-bounded-complementation-duality-multi-branch.pdf) | 96,405 | `df998bd9b08d2d17405ee4eb42b72dab85fab1faa63375aac4582df030155df2` | [Zenodo](https://zenodo.org/records/25312537/files/Jung_2026_multiplicity-bounded-complementation-duality-multi-branch.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `C_UNITARY_H6_PASS ast=(0, 0, 0, 0, 0, 0, 0) id_checks=186 full_cases=10 table_cases=9 nc1=True nc2_val=9 nc3_2b=3_true=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25312537](https://doi.org/10.5281/zenodo.25312537) |

## Cite

```bibtex
@misc{jung25312536,
  author = {Jung, Henry Chan},
  title = {Multiplicity-bounded complementation duality, multi-branch reduction, and primorial ceiling rescues in unitary practical numbers},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25312537}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
