# Rank and cycle statistics for colored rook monoids and the symplectic Renner monoid

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-30 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25794384](https://doi.org/10.5281/zenodo.25794384) · [All versions: 10.5281/zenodo.25614827](https://doi.org/10.5281/zenodo.25614827) · [Zenodo record](https://zenodo.org/records/25794384)

**Keywords:** colored rook monoid, symplectic Renner monoid, rook monoid, rank polynomial, cycle statistics, Laguerre asymptotics, hyperoctahedral group, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Motivated by the open problem posed by Diaconis and Lindroth (arXiv:2612.29719v1), we extend rank, cycle-vertex, and length statistics from the rook monoid R_(n) to the colored rook monoids R_(n)^((m)) (n × n partial permutation matrices with nonzero entries in C_(m), sometimes denoted C_(m)≀R_(n)) and the symplectic Renner monoid R_(n)^(Sp). For R_(n)^((m)), we derive the mean recurrence μ_(n) = mn²/((2mn + 1 − m) − mμ_(n − 1)), the exact variance identity, the mean expansion n - √(n/m) + (m+2)/(4m) - d n^-1/2 + (m^2+4)/(64m)n^-1 + O(n^-3/2) with d = (−m² + 8m + 4)/(32m^(3/2)), the variance expansion Var(X_n^(m)) = (1)/(2)√(n/m) - (1)/(2m) + (m+2)(m+6)64m^3/2 n^-1/2 + (m^2-4)/(64m) n^-1 + O(n^-3/2), the exact third cumulant _3 = Var(X_n^(m))(2(n-μ_n)+1/m) - μ_n/m = -(1)/(4)√(n/m) + (1)/(2m) + m^2-8m-36128m^3/2 n^-1/2 + O(n^-1), and the cycle-vertex tail Pr (N ≥ j) = m^(j)n!|R_(n − j)^((m))|/((n − j)!|R_(n)^((m))|), giving N/√(mn) Exp(1) via a uniform product expansion. Because the rank polynomial is R_(n)(mx), the Berry–Esseen bound of Diaconis and Lindroth carries over for all n ≥ 2. For R_(n)^(Sp), using the known order formula of Li–Li–Cao and the admissible-set description of Li–Renner and Koo–Li, we show the rank polynomial fails unimodality and real-rootedness for all n ≥ 2 (its support has internal zeros, so it is not log-concave in the no-internal-zeros/PF2 sense; the bare inequalities a_(k)² ≥ a_(k − 1)a_(k + 1) do hold for n ≥ 3), while the singular part obeys a distinct cycle law: Pr (N ≥ j) = 2^(j)(n)_(j)|R_(n − j)⁽⁴⁾|/|R_(n)⁽⁴⁾|, yielding N ⇒ Geom₀(1/2) (with Pr (N = j) = 2^(−(j + 1))), total cycles ⇒ Poisson(ln 2) via the uniform bound 𝔼[C_(j)] ≤ 1/(j2^(j)), and Pr (no cycle) → 1/2; the same Geom₀(1/2) and Poisson limits hold for both the odd (type B_(n)) and even (type D_(n)) orthogonal Renner monoids. Finally, for the standardized signed permutation in W(B_(r)), we record the asymptotic length shifts -3/√(2), 0, and +3/√(2) under explicit type-A Solomon position corrections X and Y.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| renner-monoid-rank-statistics-reproduction-1.0.5.zip |  | `3e7d6df0ba17a4986b1de4188cd1ec01b1a8cc6224e5313d43d49a661733bdc2` | [Zenodo](https://zenodo.org/records/25794384/files/renner-monoid-rank-statistics-reproduction-1.0.5.zip?download=1) |
| Jung_2026_renner-monoid-rank-statistics.pdf |  | `ba0b5225f67db685fdc862e900bce35bf7ce901ac62219f714f9b65e33f023c5` | [Zenodo](https://zenodo.org/records/25794384/files/Jung_2026_renner-monoid-rank-statistics.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `renner-monoid-rank-statistics-1.0.1`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `RennerRank.lean`: ` Quot.sound]`
- `renner_rank_checks.c` (-O0, -O3): `TOTAL_FNV1A_64=79c303528c2f6d2e`
- `check_independent_renner_rank.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `renner_rank_checks.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=79c303528c2f6d2e`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25794384](https://doi.org/10.5281/zenodo.25794384) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25768553](https://doi.org/10.5281/zenodo.25768553) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25722010](https://doi.org/10.5281/zenodo.25722010) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25660378](https://doi.org/10.5281/zenodo.25660378) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626364](https://doi.org/10.5281/zenodo.25626364) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614828](https://doi.org/10.5281/zenodo.25614828) |

## Cite

```bibtex
@misc{jung25614827,
  author = {Jung, Henry Chan},
  title = {Rank and cycle statistics for colored rook monoids and the symplectic Renner monoid},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25794384}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
