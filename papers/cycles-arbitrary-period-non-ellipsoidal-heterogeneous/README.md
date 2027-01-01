# Cycles of Arbitrary Period in Non-Ellipsoidal Heterogeneous Hegselmann–Krause Dynamics: A Conditional Characterization

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.11 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25755472](https://doi.org/10.5281/zenodo.25755472) · [All versions: 10.5281/zenodo.25579995](https://doi.org/10.5281/zenodo.25579995) · [Zenodo record](https://zenodo.org/records/25755472)

**Keywords:** Hegselmann--Krause dynamics, opinion dynamics, non-ellipsoidal norms, periodic orbits, convex geometry, Olovjanishnikov theorem, B2AGI, Transoperability, Theory of Transoperability, ToT, Olovjanishnikov's theorem

## Abstract

Subject to the dual-density condition in Step 5 (not needed for differentiable norms), we prove the main conjecture posed in Section 6.3 (p. 12) of Proskurnikov and Zabarianska (arXiv:2611.21656v1): in any dimension d ≥ 3, a norm ∥⋅∥ on ℝ^(d) satisfies the five-agent escape criterion of their Proposition 4 for some (equivalently, every) integer minimal period m ≥ 2 if and only if ∥⋅∥ is not induced by an inner product (equivalently, its closed unit ball B is not an ellipsoid). Consequently, subject to the same condition, every non-ellipsoidal norm in dimension d ≥ 3 admits strict-inequality five-agent heterogeneous Hegselmann–Krause periodic orbits of every minimal period m ≥ 2 and coexistence of all minimal periods 2, …, M. (The dual-density obligation is needed only under the standing assumption det (f₁, f₂, f₃) = 0 for every smooth balanced triple; bodies such as the cube, where dual density fails, are closed directly by the escape lemma, and for norms differentiable away from 0, dual density holds automatically via the Gauss map, giving without the dual-density hypothesis.) The proof combines a Jordan–von Neumann reduction to d = 3, a first-order escape lemma for smooth balanced triples on bd (B), a planar intersection rigidity argument (Reidemeister, Ewald–Larman–Rogers, and Fubini/Coarea), central symmetry of half-height sections, a Hausdorff-continuity transfer from dense smooth tangent sections to all tangent sections in the closure of the smooth supporting set, and Olovjanishnikov’s characterization of ellipsoids. We explicitly distinguish the algebraic identities and finite-norm witnesses verified by exact rational Python scripts and Pure Init Lean 4 from the continuum convex-geometric steps argued analytically in prose, modulo dual density in the non-differentiable case.

Open question. Open: (a) Prove (or refute), for non-smooth norms, the dual-density closure F_D = bd(B^) under the standing assumption det (f₁, f₂, f₃) = 0 in Step 5 (statements (A)–(B) are proved in Step 3, so Theorem (in the paper) holds for every differentiable norm without further hypotheses); formalization in a proof assistant (e.g., Mathlib) is a subsequent step. (b) What is the sharpest quantitative bound on ε = ε(m, ∥⋅∥) and the confidence-radius separation in (in the paper) as a function of the … Start here: For the family ∥x∥_(η) = ∥x∥₂ + η∥x∥₁ (η > 0) and the cyclic smooth triple in directions (2, −1, −1), (−1, 2, −1), (−1, −1, 2), the supporting functionals are f_i = d_i/√(6) + sign(d_i), giving the exact determinant (f_1,f_2,f_3) = -(8^2 …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_cycles-arbitrary-period-non-ellipsoidal-heterogeneous.pdf |  | `c9731b9a1431416026215ddf93a2f710a57d0e5b716d39bf7be08814ab4ff970` | [Zenodo](https://zenodo.org/records/25755472/files/Jung_2026_cycles-arbitrary-period-non-ellipsoidal-heterogeneous.pdf?download=1) |
| cycles-arbitrary-period-non-ellipsoidal-heterogeneous-reproduction-1.0.11.zip |  | `0ffef8a6f96582105f355ebb269215db3b54cbd731263912e7e35f9e1cf7d443` | [Zenodo](https://zenodo.org/records/25755472/files/cycles-arbitrary-period-non-ellipsoidal-heterogeneous-reproduction-1.0.11.zip?download=1) |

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
| 1.0.11 | 2026-12-29 | [10.5281/zenodo.25755472](https://doi.org/10.5281/zenodo.25755472) |
| 1.0.10 | 2026-12-29 | [10.5281/zenodo.25747933](https://doi.org/10.5281/zenodo.25747933) |
| 1.0.9 | 2026-12-29 | [10.5281/zenodo.25742237](https://doi.org/10.5281/zenodo.25742237) |
| 1.0.8 | 2026-12-29 | [10.5281/zenodo.25739848](https://doi.org/10.5281/zenodo.25739848) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25735882](https://doi.org/10.5281/zenodo.25735882) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25720598](https://doi.org/10.5281/zenodo.25720598) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25669592](https://doi.org/10.5281/zenodo.25669592) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25642111](https://doi.org/10.5281/zenodo.25642111) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25628609](https://doi.org/10.5281/zenodo.25628609) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618127](https://doi.org/10.5281/zenodo.25618127) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25612153](https://doi.org/10.5281/zenodo.25612153) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579996](https://doi.org/10.5281/zenodo.25579996) |

## Cite

```bibtex
@misc{jung25579995,
  author = {Jung, Henry Chan},
  title = {Cycles of Arbitrary Period in Non-Ellipsoidal Heterogeneous Hegselmann–Krause Dynamics: A Conditional Characterization},
  year = {2026},
  version = {1.0.11},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25755472}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
