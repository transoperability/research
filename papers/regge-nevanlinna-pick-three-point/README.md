# Three-Point Nevanlinna–Pick Closed Form, Shift-Hierarchy Independence, and a Four-Node Obstruction for Regge Trajectories

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25621288](https://doi.org/10.5281/zenodo.25621288) · [All versions: 10.5281/zenodo.25613896](https://doi.org/10.5281/zenodo.25613896) · [Zenodo record](https://zenodo.org/records/25621288)

**Keywords:** Regge trajectories, Nevanlinna-Pick positivity, exact rational arithmetic, multi-shift hierarchy, B2AGI, Transoperability, Theory of Transoperability, ToT, Nevanlinna--Pick positivity, Schur--Pick determinant

## Abstract

Banerjee, Chakraborty, Gupta, and Majumdar (arXiv:2612.35453v1, 21 December 2026) apply Nevanlinna–Pick positivity to leading Regge trajectories, deriving the Pick matrix in Eq. (5.12), the 2 × 2 concavity condition in Eqs. (5.13)–(5.14), and multi-shift constraints at integer and non-integer q. The criterion that a Pick matrix be positive semidefinite is classical (Pick 1916; Nevanlinna 1919), and the kernel P_(ij) = (d_(i) + d_(j))/(x_(i) + x_(j)) is the standard symmetric Pick form (Fasino–Olshevsky). Our contribution is the explicit three-point interval and non-flattening threshold for this kernel in the Regge setting of Banerjee et al., together with exact rational witnesses; we derive no new mass bound, and the witnesses are abstract sequences rather than exhibited physical trajectories. First, for any three nodes 0 < x < y < z with values (a, b, c) and ratio r = b/a ∈ [x/y, y/x], the 3 × 3 Pick matrix is positive semidefinite if and only if c ∈ [L, U], where L = Cab/(Ba − Ab) and U = (Bb − Aa)/C with A = x(z² − y²), B = y(z² − x²), and C = z(y² − x²). At the threshold r = R:= (x² + yz)/[x(y + z)] the lower endpoint equals b; for r > R positivity forces c > b strictly (specializing to R = 7/5 at nodes (1, 2, 3)). Second, comparing shifted kernels at q = 0 (4 × 4) and q = 1 (3 × 3) on p = (1, 2, 3, 4) with M = (1, 3/2, 19/10, M₄) yields exact rational witnesses showing bi-directional independence between the two shifts and showing that both can hold simultaneously while increment concavity fails. Third, we construct an explicit four-node strictly increasing, strictly concave sequence on (1, 2, 3, 4) (including the origin slope) for which all 14 proper principal minors are strictly positive yet det P₄ = −114253/1938591586713600 < 0. All theorems are proved algebraically over ℚ, and exact rational verification checks are archived in evidence/verify_regge_pick.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_regge-nevanlinna-pick-three-point.pdf](Jung_2026_regge-nevanlinna-pick-three-point.pdf) | 102,560 | `44d5cdcf211d5f9f27e73704f3b666db47a19c16a9bba4d4fad3fed9d00c836d` | [Zenodo](https://zenodo.org/records/25621288/files/Jung_2026_regge-nevanlinna-pick-three-point.pdf?download=1) |
| regge-nevanlinna-pick-three-point-reproduction-1.0.1.zip | 122,301 | `95df2e380dee6c3b4bf38654a99af79fa9a44d722dec03e03026a85a55d8d359` | [Zenodo](https://zenodo.org/records/25621288/files/regge-nevanlinna-pick-three-point-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_regge_pick.py` (-ISB, -ISBO): `SUMMARY | 22/22 ALL_PASS | RC=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25621288](https://doi.org/10.5281/zenodo.25621288) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25613897](https://doi.org/10.5281/zenodo.25613897) |

## Cite

```bibtex
@misc{jung25613896,
  author = {Jung, Henry Chan},
  title = {Three-Point Nevanlinna–Pick Closed Form, Shift-Hierarchy Independence, and a Four-Node Obstruction for Regge Trajectories},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25621288}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
