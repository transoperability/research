# Three-Point Nevanlinna–Pick Bounds for Regge Trajectories

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2027-01-02 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25875851](https://doi.org/10.5281/zenodo.25875851) · [All versions: 10.5281/zenodo.25613896](https://doi.org/10.5281/zenodo.25613896) · [Zenodo record](https://zenodo.org/records/25875851)

**Keywords:** Regge trajectories, Nevanlinna-Pick positivity, exact rational arithmetic, multi-shift hierarchy, B2AGI, Transoperability, Theory of Transoperability, ToT, Nevanlinna--Pick positivity, Schur--Pick determinant

## Abstract

Banerjee, Chakraborty, Gupta, and Majumdar (arXiv:2612.35453v1, 21 December 2026) apply Nevanlinna–Pick positivity to leading Regge trajectories, deriving the Pick matrix in Eq. (5.12), the 2 × 2 concavity condition in Eqs. (5.13)–(5.14), and multi-shift constraints at integer and non-integer q. The criterion that a Pick matrix be positive semidefinite is classical (Pick 1916; Nevanlinna 1919), and the kernel P_(ij) = (d_(i) + d_(j))/(x_(i) + x_(j)) is the standard symmetric Pick form (Fasino–Olshevsky). Our contribution is the explicit three-point interval and non-flattening threshold for this kernel in the Regge setting of Banerjee et al., together with exact rational witnesses; we derive no new mass bound, and the witnesses are abstract sequences rather than exhibited physical trajectories. First, for any three nodes 0 < x < y < z with values (a, b, c) and ratio r = b/a ∈ [x/y, y/x], the 3 × 3 Pick matrix is positive semidefinite if and only if c ∈ [L, U], where L = Cab/(Ba − Ab) and U = (Bb − Aa)/C with A = x(z² − y²), B = y(z² − x²), and C = z(y² − x²). At the threshold r = R:= (x² + yz)/[x(y + z)] the lower endpoint equals b; for r > R positivity forces c > b strictly (specializing to R = 7/5 at nodes (1, 2, 3)), and the interval width U − L is maximized exactly at r = R. The proof hinges on four boundary inequalities that factor into products of positive terms. Second, comparing the q = 1 shifted kernel of Banerjee et al. (3 × 3, spins 2, 3, 4) with an abstract q = 0 extension (4 × 4, M₀(0) = 0, outside the range J(0) < q in which Banerjee et al. derive their family) on p = (1, 2, 3, 4) with M = (1, 3/2, 19/10, M₄) yields exact rational witnesses showing bi-directional independence between the two conditions and showing that both can hold simultaneously while increment concavity fails (in particular, Witness C shows that the in-family q = 1 condition alone does not imply increment concavity). Third, we construct an explicit four-node strictly increasing, strictly concave sequence on (1, 2, 3, 4) (including the origin slope) for which all 14 proper principal minors are strictly positive yet det P₄ = −114253/1938591586713600 < 0. Fourth, for general n ≥ 2, det P_(n) factors as 2^(n)det M_(ev)det M_(od)/∏_(i, j)(x_(i) + x_(j)) over parity Vandermonde-type matrices M_(ev), M_(od), so for rational data the discriminant of det P_(n)(d_(n)) is a rational square and, when the leading prefix P_(n − 1) is positive definite, the admissible interval for d_(n) is bounded by the distinct roots of the two parity factors, ordered by the parity of #{i < n: x_(i) < x_(n)}. All theorems are proved algebraically over ℚ, and exact rational verification checks are archived in evidence/verify_regge_pick.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_regge-nevanlinna-pick-three-point.pdf](Jung_2026_regge-nevanlinna-pick-three-point.pdf) | 127,592 | `2f0c7e39a0fde51953e9096ffee3d78ab1aba4d6fb28bb3e1818c30891bcc625` | [Zenodo](https://zenodo.org/records/25875851/files/Jung_2026_regge-nevanlinna-pick-three-point.pdf?download=1) |
| regge-nevanlinna-pick-three-point-reproduction-1.0.8.zip | 158,548 | `38435271322d2fac06deccd7800a03b59f00ea0c44ea887b2c5d633263881958` | [Zenodo](https://zenodo.org/records/25875851/files/regge-nevanlinna-pick-three-point-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_regge_pick.py` (-ISB, -ISBO): `SUMMARY | 24/24 ALL_PASS | RC=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2027-01-02 | [10.5281/zenodo.25875851](https://doi.org/10.5281/zenodo.25875851) |
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25777517](https://doi.org/10.5281/zenodo.25777517) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25744912](https://doi.org/10.5281/zenodo.25744912) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25702449](https://doi.org/10.5281/zenodo.25702449) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25688440](https://doi.org/10.5281/zenodo.25688440) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25683364](https://doi.org/10.5281/zenodo.25683364) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25621288](https://doi.org/10.5281/zenodo.25621288) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25613897](https://doi.org/10.5281/zenodo.25613897) |

## Cite

```bibtex
@misc{jung25613896,
  author = {Jung, Henry Chan},
  title = {Three-Point Nevanlinna–Pick Bounds for Regge Trajectories},
  year = {2027},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25875851}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
