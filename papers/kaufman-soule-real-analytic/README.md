# Multistationarity with real-analytic rates: a counterexample to Kaufman and Soulé's conjecture and an unconditional edge-sense dichotomy

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25751631](https://doi.org/10.5281/zenodo.25751631) · [All versions: 10.5281/zenodo.25548613](https://doi.org/10.5281/zenodo.25548613) · [Zenodo record](https://zenodo.org/records/25751631)

**Keywords:** chemical reaction networks, multistationarity, real-analytic kinetics, Kaufman-Soul\'e conjecture, reaction-labelled influence graph, Cauchy-Binet, Cauchy-Riemann, Condition (C), B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Kaufman and Soulé (2019, arXiv:1903.06499) conjectured a necessary condition for multistationarity in chemical reaction networks: if the species formation rate map has multiple nondegenerate steady states and satisfies Condition (C), then the reaction-labelled influence graph (RLIG) either contains two admissible s-hoopings of opposite signs at one concentration or contains a “variable” admissible s-hooping. The conjecture is known for strictly monotonic kinetics by work of Wiuf and Feliu (2013) and Feliu and Wiuf (2015), and a three-species counterexample with continuously differentiable (C¹) positive rates was constructed by T. Correia (2026, Zenodo 10.5281/zenodo.24993086), who explicitly left the real-analytic (C^(ω)) case outside its scope. Here we settle the real-analytic case on the positive orthant ℝ_(> 0)^(n) under the intended hooping-sign reading and prove an unconditional edge-sense variant. (1) Under the intended hooping-sign reading of “variable” (where a hooping is variable if its total sign changes), we construct an explicit three-species strictly positive rational network satisfying Condition (C) on all 528 qualifying Jacobian-product pairs in which every occurring admissible 2-hooping has constant total sign −1 (), together with a five-parameter open rational family for which Cauchy–Riemann structure, global strict positivity, and steady-state determinants are certified (Condition (C) is verified on the base instance (2, 1, 2, 10, 10), outside the C > C_(min) domain, via the sharper certificate of). (2) Under our edge-sense variant (requiring an individual edge derivative ∂K_(j)/∂c_(i) to change sign), we prove unconditionally—without Condition (C) or rate positivity, under the stated real-analyticity, same-class, and d(c, K) ≠ 0 hypotheses—that two distinct nondegenerate steady states in one stoichiometric compatibility class force either opposite-sign admissible s-hoopings at a single point or an edge-variable admissible s-hooping (). (3) We also record a cautionary polynomial example: if RLIG edges are labelled by the sign of the aggregate derivative (producing reaction if positive, consuming if negative) rather than by the contributing reaction, edge-sense variability becomes vacuous by construction and a strictly positive polynomial network satisfying Condition (C) on all 306 qualifying pairs has two disjoint fixed-sign labelled hoopings (Proposition); this sign-labelling rule is not the one used in. Finally, adding positive linear decay to creates a hooping whose sign flips, so this particular construction does not survive that modification (); whether a boundary-vanishing reactant-monotone counterexample exists remains open. All algebraic, positivity, and Condition (C) checks are verified in exact rational arithmetic; the accompanying Lean 4 file checks only the finite algebraic sign-collapse lemmas, not the analytic steps of.

Open question. For real-analytic rates on ℝ_(> 0)^(n), the intended hooping-sign reading of Conjecture 1 of Kaufman and Soulé fails even for strictly positive rational rates satisfying Condition (C) (Theorem (in the paper)), closing the real-analytic case left open by Correia [cited in the paper]. Our edge-sense variant holds unconditionally without Condition (C) or rate positivity (Theorem (in the paper)). Proposition (in the paper) records that a sign-labelling rule makes edge-sense variability vacuous by …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_kaufman-soule-real-analytic.pdf |  | `a1131bfa4ee526a39dcb78ca909b5d23c2945ce1c23754ebc757ed48371c905e` | [Zenodo](https://zenodo.org/records/25751631/files/Jung_2026_kaufman-soule-real-analytic.pdf?download=1) |
| kaufman-soule-real-analytic-reproduction-1.0.4.zip |  | `5d6ab37e15f57e81711b3c02196f46d193ef600b174b898873be9f370f2766be` | [Zenodo](https://zenodo.org/records/25751631/files/kaufman-soule-real-analytic-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `KsDichotomyFiniteAlgebra.lean`: `'KsDichotomyFiniteAlgebra.ks_prop1_witness' does not depend on any axioms`
- `verify_ks_condition_c.py` (-ISB, -ISBO): `  max|3x3 minor|=2, triples=10, pos=2, neg=3, sum=0`
- `verify_ks_dichotomy.py` (-ISB, -ISBO): `PROPOSITION_1_SIGN_LABELLING: PASS | contributing_labels=1 (edge-variable) | sign_labels=2 (fixed-sign, vacuous by const`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25751631](https://doi.org/10.5281/zenodo.25751631) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25627358](https://doi.org/10.5281/zenodo.25627358) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618211](https://doi.org/10.5281/zenodo.25618211) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25610021](https://doi.org/10.5281/zenodo.25610021) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25548614](https://doi.org/10.5281/zenodo.25548614) |

## Cite

```bibtex
@misc{jung25548613,
  author = {Jung, Henry Chan},
  title = {Multistationarity with real-analytic rates: a counterexample to Kaufman and Soulé's conjecture and an unconditional edge-sense dichotomy},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25751631}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
