# Exact Algebraic Structure of the Linear Dispersion Relation in a Moist Shallow-Water Model of Convective Self-Aggregation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25617396](https://doi.org/10.5281/zenodo.25617396) · [All versions: 10.5281/zenodo.25580788](https://doi.org/10.5281/zenodo.25580788) · [Zenodo record](https://zenodo.org/records/25617396)

**Keywords:** moist shallow-water model, convective self-aggregation, Routh-Hurwitz stability, dispersion relation, Lean 4 formalization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We examine the exact algebraic structure of the linear dispersion relation derived by Yang (arXiv:2612.35762v1, 2026) for a moist shallow-water model of convective self-aggregation. All results here lie strictly inside the linear theory of that model; vapor buoyancy and rotation on an f-plane are not addressed. First, clearing Yang’s Eq. (14) yields the cubic P(σ) = σ³ + a₂σ² + a₁σ + a₀ (Yang’s Eq. S19, Text S3), in which the nondimensional effective gross moist stability M̂ enters only through a₀. Second, substituting M̂ = 1 − x expands the Routh–Hurwitz determinant H₂ = a₁a₂ − a₀ into a sum of 28 strictly positive monomials and zero negative monomials. Consequently, for all M̂ ≤ 1, no root pair crosses the imaginary axis (no Hopf bifurcation), and the unique growing mode is real and exists if and only if a₀ < 0; moreover, for M̂ < 0 every nonnegative real root—in particular every growing mode—satisfies σ < σ_(*), directly from Eq. (14) with F_(K) ≤ 1 (and obeys the sharper wavenumber-dependent ceiling |M̂|/(τ_(CD)(1 + u)²) − 1/τ_(q)). For M̂ > 1, holding F_(K) fixed in the large-w² limit yields the Hopf threshold M_(Hopf) = 1 + (r_(u) + r_(r) + r_(H))/r_(D). Third, setting σ = 0 reduces the neutral curve to a unimodal function Φ(u) in u = l_(c)²K² whose denominator-cleared derivative numerator N(y) (y = 1 + u) obeys N^(″)(y) < 0 globally; an unstable band exists in the linear theory if and only if Λ² < max_(u)Φ(u), and whenever it exists the exact cutoffs are strictly bracketed on both sides by Yang’s asymptotic expressions Eqs. (15)–(16). Fourth, we prove an exact identity for (1 + u)³∂P/∂(K²) and note how a leading-order elimination recovers the form of Yang’s peak-wavenumber scaling Eq. (19). Illustrative benchmark parameters (explicitly distinguished from Yang’s Table S1 reference set) are cross-checked by three pure-rational Python scripts, a standalone exact-integer C99 verifier, and a dependency-free Lean 4 formalization over ℤ. No prior result presenting this exact algebraic decomposition was found in arXiv/Zenodo searches.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-algebraic-structure-linear-dispersion-relation-reproduction-1.0.5.zip |  | `cf4e8a8b483783dd17e5f21e7165adb9f681b10eae8887656f460007546d7242` | [Zenodo](https://zenodo.org/records/25617396/files/exact-algebraic-structure-linear-dispersion-relation-reproduction-1.0.5.zip?download=1) |
| Jung_2026_exact-algebraic-structure-linear-dispersion-relation.pdf |  | `3cd0c15019a17e6459cea4b891df7667a71eb3e1bedcaebcda704e5bd86cc709` | [Zenodo](https://zenodo.org/records/25617396/files/Jung_2026_exact-algebraic-structure-linear-dispersion-relation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MoistShallowWaterLinear.lean`: `'MoistShallowWaterLinear.thm4b_eq19_reference_scales_and_rce' does not depend on any axioms`
- `verify_moist_sw.c` (-O0, -O3): `SUMMARY | PASSED=5 | FAILED=0`
- `check_independent_moist_shallow_water.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `moist_shallow_water_exact_checks.py` (-ISB, -ISBO): `SUMMARY: PASS (16/16 gates)`
- `moist_shallow_water_replay_checks.py` (-ISB, -ISBO): `CANONICAL_DIGEST: dfd91d32e2ff46612c571990ad772ba263c59f59d7cd54cb63640b06bdb87956`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25617396](https://doi.org/10.5281/zenodo.25617396) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25607203](https://doi.org/10.5281/zenodo.25607203) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25587563](https://doi.org/10.5281/zenodo.25587563) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25585350](https://doi.org/10.5281/zenodo.25585350) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25580789](https://doi.org/10.5281/zenodo.25580789) |

## Cite

```bibtex
@misc{jung25580788,
  author = {Jung, Henry Chan},
  title = {Exact Algebraic Structure of the Linear Dispersion Relation in a Moist Shallow-Water Model of Convective Self-Aggregation},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25617396}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
