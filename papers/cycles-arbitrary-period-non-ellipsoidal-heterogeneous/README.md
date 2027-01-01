# Cycles of Arbitrary Period in Non-Ellipsoidal Heterogeneous Hegselmann–Krause Dynamics

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25642111](https://doi.org/10.5281/zenodo.25642111) · [All versions: 10.5281/zenodo.25579995](https://doi.org/10.5281/zenodo.25579995) · [Zenodo record](https://zenodo.org/records/25642111)

**Keywords:** Hegselmann--Krause dynamics, opinion dynamics, non-ellipsoidal norms, periodic orbits, convex geometry, Olovjanishnikov theorem, B2AGI, Transoperability, Theory of Transoperability, ToT, Olovjanishnikov's theorem

## Abstract

Subject to the three measure-theoretic obligations (A)–(C) in Step 3 and the dual-density condition in Step 5, we prove the main conjecture posed in Section 6.3 (p. 12) of Proskurnikov and Zabarianska (arXiv:2611.21656v1): in any dimension d ≥ 3, a norm ∥⋅∥ on ℝ^(d) satisfies the five-agent escape criterion of their Proposition 4 for some (equivalently, every) integer minimal period m ≥ 2 if and only if ∥⋅∥ is not induced by an inner product (equivalently, its closed unit ball B is not an ellipsoid). Consequently, subject to the same obligations, every non-ellipsoidal norm in dimension d ≥ 3 admits strict-inequality five-agent heterogeneous Hegselmann–Krause periodic orbits of every minimal period m ≥ 2 and coexistence of all minimal periods 2, …, M. (The dual-density obligation is needed only under the standing assumption det (f₁, f₂, f₃) = 0 for every smooth balanced triple; bodies such as the cube, where dual density fails, are closed directly by the escape lemma.) The proof combines a Jordan–von Neumann reduction to d = 3, a first-order escape lemma for smooth balanced triples on bd (B), a planar intersection rigidity argument (Reidemeister, Ewald–Larman–Rogers, and Fubini/Coarea under explicitly listed measure-theoretic obligations (A)–(C)), central symmetry of half-height sections, a Hausdorff-continuity transfer from dense smooth tangent sections to all tangent sections in the closure of the smooth supporting set, and Olovjanishnikov’s characterization of ellipsoids. We explicitly distinguish the algebraic identities and finite-norm witnesses verified by exact rational Python scripts and Pure Init Lean 4 from the continuum convex-geometric steps proved analytically in prose.

Open question. Open: (a) Prove (or refute) the continuum measure-theoretic obligations (A)–(C) in Step 3 and the dual-density closure F_D = bd(B^) under the standing assumption det (f₁, f₂, f₃) = 0 in Step 5; formalization in a proof assistant (e.g., Mathlib) is a subsequent step. (b) What is the sharpest quantitative bound on ε = ε(m, ∥⋅∥) and the confidence-radius separation in (in the paper) as a function of the Banach–Mazur distance d_(BM)((ℝ^(d), ∥⋅∥), ℓ₂^(d))? Start here: Compute the exact dependence of |det (f₁, f₂, f₃)| on η > 0 for the family of norms ∥x∥_(η) = ∥x∥₂ + η∥x∥₁ as η → 0⁺ using the cyclic smooth triple (2, −1, −1), (−1, 2, −1), (−1, −1, 2) from our verification script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_cycles-arbitrary-period-non-ellipsoidal-heterogeneous.pdf](Jung_2026_cycles-arbitrary-period-non-ellipsoidal-heterogeneous.pdf) | 113,620 | `134f92dedcc9f47728f1b9b17ffda3a17d64ffd8c92cd5b05aa00f71ffd8949c` | [Zenodo](https://zenodo.org/records/25642111/files/Jung_2026_cycles-arbitrary-period-non-ellipsoidal-heterogeneous.pdf?download=1) |
| cycles-arbitrary-period-non-ellipsoidal-heterogeneous-reproduction-1.0.4.zip | 141,718 | `7395f77402f53d48586aa1d504be85ee22bb458e7d7254047f46b472efbff2dd` | [Zenodo](https://zenodo.org/records/25642111/files/cycles-arbitrary-period-non-ellipsoidal-heterogeneous-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `hk_nonellipsoidal_identities.lean`: `'HKNonEllipsoidalIdentities.thm8b_d4_cylinder_lift_m2_escape' does not depend on any axioms`
- `audit_hk_nonellipsoidal.py` (-ISB, -ISBO): `OVERALL_STATUS: PASS (6/6 PILLARS)`
- `verify_hk_nonellipsoidal.py` (-ISB, -ISBO): `INTERNAL_SHA256=4256a3cb8a00223dd288f245c5044e58bc55b30e05dc613eccc38a44658747bc`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25642111](https://doi.org/10.5281/zenodo.25642111) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25628609](https://doi.org/10.5281/zenodo.25628609) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618127](https://doi.org/10.5281/zenodo.25618127) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25612153](https://doi.org/10.5281/zenodo.25612153) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579996](https://doi.org/10.5281/zenodo.25579996) |

## Cite

```bibtex
@misc{jung25579995,
  author = {Jung, Henry Chan},
  title = {Cycles of Arbitrary Period in Non-Ellipsoidal Heterogeneous Hegselmann–Krause Dynamics},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25642111}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
