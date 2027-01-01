# Complementation Duality and Primorial Rescues in Unitary Practical Numbers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2027-01-02 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25870222](https://doi.org/10.5281/zenodo.25870222) · [All versions: 10.5281/zenodo.25312536](https://doi.org/10.5281/zenodo.25312536) · [Zenodo record](https://zenodo.org/records/25870222)

**Keywords:** practical numbers, unitary divisors, bounded multiplicity, complementation duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on the unitary-practical framework of and its c = 1 sub-greedy duality, we remove three structural restrictions: the c = 1 cap on complementation duality and triangular deficit bounds, the 1-unitary-practicality hypothesis on the base m, and the upper-half restriction q > (c)/(2)σ^*(m) on exact reduction. First, we give a self-contained characterization of c-unitary practical numbers. Second, for any finite c ≥ 1, any c-unitary practical integer m ≥ 2, and any coprime prime power q satisfying (c)/(2)σ^*(m) < q ≤ cσ^*(m)+1, we prove c-bounded complementation duality ℓ_(c)^(*)(m; cσ^(*)(m) − u) = c 2^(ω(m)) − L_(c)^(*)(m; u), an exact two-branch reduction for ℓ_(c)^(*)(qm; x), and the explicit c-triangular deficit lower bound f_c^*(qm) ≥ f_c^*(m) + c 2^ω(m) - ⌊(√(c^2+8cΔ_c)-c)/2⌋ (where Δ_(c):= 1 + cσ^(*)(m) − q) over the full range, including the endpoint q = (cσ^(*)(m) + 1)/2, via the minimum-sum identity S_min(r,c) = (r(r+c)+s(c-s))/(2c) (r = kc + s, 0 ≤ s < c). At Δ_(c) = 0, this yields f_(c)^(*)(qm) = f_(c)^(*)(m) + c 2^(ω(m)) even when m is not 1-unitary practical (e.g. m = 12, c = 2, q = 41, giving f₂^(*)(492) = 11). Third, along primorials m_(k) (the product of the first k primes; m₃ = 30, m₄ = 210, m₅ = 2310, m₆ = 30030, m₇ = 510510), blocked c-greedy ceilings are rescued by the largest coprime prime power below the ceiling, attaining exact equality to the c-triangular bound in all rows through m₅ (including f₃^(*)(210 ⋅ 1723) = 49, f₄^(*)(210 ⋅ 2297) = 63, and f_(c)^(*)(2310 ⋅ q) = 62, 97,131 for c = 2, 3, 4); at m₆ = 30030 we obtain f_(c)^(*)(30030 ⋅ q) = 126,183,260, where c = 3 (Δ₃ = 56) is the first row breaking triangular equality (182 < 183) while preserving sharp L_(c)^(*)-deficit equality; and at m₇ = 510510 we obtain f_(c)^(*)(510510 ⋅ q) = 259,389,508, where c = 4 (Δ₄ = 24) is the first primorial row breaking sharp L_(c)^(*)-deficit equality (507 < 508). Fourth, for every coprime prime power q with 2 ≤ q ≤ cσ^(*)(m) + 1, we prove an exact (K + 1)-branch reduction for ℓ_(c)^(*)(qm; qa + b) over 0 ≤ t ≤ min (a, ⌊(cσ^(*)(m) − b)/q⌋) (K:= ⌊cσ^(*)(m)/q⌋), resolving sub-half cases such as (m, c, q) = (30, 1, 19) at x = 45, where two branches yield 3 while t = 2 achieves ℓ₁^(*)(570; 45) = 2.

Open question. Characterize (i) which (m, c, Δ_(c)) with m c-unitary practical and Δ_(c) ≥ 1 achieve exact equality L_c^*(m; Δ_c) = ⌊(√(c^2+8cΔ_c)-c)/2⌋ along the primorial sequence m_(k) as k grows (first failing among the rows of Table (in the paper) at (m₆, c) = (30030, 3), Δ₃ = 56, while an earlier sub-maximal failure occurs at (m, c, q) = (30, 2,113) with Δ₂ = 32, where the triangular bound gives 10 but the ten smallest 2-bounded summands from 𝒰(30) (1, 1, 2, 2, 3, 3, 5, 5, 6, 6) sum to 34 > 32, forcing … Start here. Compare the exact values of L_(c)^(*)(m_(k); Δ_(c)) and f_(c)^(*)(qm_(k)) for k ∈ {3, 4}, c ∈ {2, 3}, and 1 ≤ Δ_(c) ≤ 12 using evidence/verify.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multiplicity-bounded-complementation-duality-multi-branch-reproduction-1.0.6.zip | 129,758 | `bd67265c3c158f2a9ac08b6c294d4f47fdebcd0a3be40d1b77781b9ce4cbb9e0` | [Zenodo](https://zenodo.org/records/25870222/files/multiplicity-bounded-complementation-duality-multi-branch-reproduction-1.0.6.zip?download=1) |
| [Jung_2026_multiplicity-bounded-complementation-duality-multi-branch.pdf](Jung_2026_multiplicity-bounded-complementation-duality-multi-branch.pdf) | 109,097 | `096e4e67f726548d83df412d9aba3ca4c23f4a297df9dfe2a6e4e6c870f72c0b` | [Zenodo](https://zenodo.org/records/25870222/files/Jung_2026_multiplicity-bounded-complementation-duality-multi-branch.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-IB, -IBO): `C_UNITARY_MULTIBRANCH_PASS ast=(0, 0, 0, 0, 0, 0, 0) id_checks=186 full_cases=10 endpoint_cases=[(2, 3, 5, 3, 3), (4, 5,`
- `verify_m7.py` (-IB, -IBO): `M7_PRIMORIAL_PASS ast=(0, 0, 0, 0, 0, 0, 0) m=510510 submax=(30, 2, 113, 32, 10, 9) rows=[(2, 3483643, 6, 4, 259, 259, 2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2027-01-02 | [10.5281/zenodo.25870222](https://doi.org/10.5281/zenodo.25870222) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25772743](https://doi.org/10.5281/zenodo.25772743) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25729490](https://doi.org/10.5281/zenodo.25729490) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25678999](https://doi.org/10.5281/zenodo.25678999) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673375](https://doi.org/10.5281/zenodo.25673375) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25654159](https://doi.org/10.5281/zenodo.25654159) |

## Cite

```bibtex
@misc{jung25312536,
  author = {Jung, Henry Chan},
  title = {Complementation Duality and Primorial Rescues in Unitary Practical Numbers},
  year = {2027},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25870222}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
