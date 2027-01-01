# Exact Deficiency Jumps and Counterexamples for Biocontrol Chemical Reaction Networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25610067](https://doi.org/10.5281/zenodo.25610067) · [All versions: 10.5281/zenodo.25579045](https://doi.org/10.5281/zenodo.25579045) · [Zenodo record](https://zenodo.org/records/25610067)

**Keywords:** chemical reaction network theory, Feinberg deficiency, biological control, predator-prey model, additional food, Crowley-Martin functional response, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Banerjee, Goyal, Biswas, Verma, and Parshad (arXiv:2612.08546v1, December 2026) analyzed a generalized predator–prey biocontrol model with predator-dependent functional response and additional food ξ ≥ 0, cast the ratio-dependent (RD), Beddington–DeAngelis (BD), and Crowley–Martin (CM) specializations as deterministic mass-action chemical reaction networks (CRNs), and formulated Conjecture 1 asserting that operations O1 and O2 increase the Feinberg deficiency δ = n − ℓ − s by exactly 1. Within the canonical one-step polynomial CRN realization (s = 1/D(u, y)), we establish three results. First, any nonnegative-coefficient rational denominator D(u, y) satisfying Assumption (A4) (F_(x)(x, y, 0) > 0 for all x, y > 0) must satisfy deg_(u)(D) ≤ 1, so D(u, y) = P₀(y) + u P₁(y) with supports A, B ⊆ ℤ_(≥ 0) (). Second, setting U(A, B):= (B A) ∩ ℤ_(≥ 1), operation O1 (adding additional food ξ > 0) changes the network invariants by Δ_(O1)(n) = 1 + 2|U(A, B)|, Δ_(O1)(ℓ) = |U(A, B)|, and Δ_(O1)(s) = 0, giving the exact formula Δ_(O1)(δ) = 1 + |U(A, B)|; consequently, Δ_(O1)(δ) = 1 holds if and only if B ∩ ℤ_(≥ 1) ⊆ A (and Corollary). Third, Conjecture 1 is false under both O1 and O2: the minimal O1 counterexample D₁(u, y) = 1 + c u y satisfies (A1)–(A4) and (2.2) yet jumps δ: 5 → 7 (Δ_(O1) = 2), an unbounded family D^((k)) realizes Δ_(O1) = 1 + k for every k ≥ 1, and inside Table 1 of the source paper itself operation O2 moves BD → CM with Δ_(O2) = 3 (and Δ_(O1 + O2) = 4) (). All results are strictly scoped to Conjecture 1 under the canonical one-step polynomial CRN realization; Conjectures 2 and 3 (local bifurcation persistence and codimension increase) and transcendental functional responses remain out of scope. Within the searched range of prior literature, no prior proof or disproof of Conjecture 1 was found.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-deficiency-jumps-counterexamples-biocontrol-chemical-reproduction-1.0.1.zip | 195,516 | `92d195f0c28de239cd96a67b47c4787e793a835e67957d0be1f39a3956058747` | [Zenodo](https://zenodo.org/records/25610067/files/exact-deficiency-jumps-counterexamples-biocontrol-chemical-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-deficiency-jumps-counterexamples-biocontrol-chemical.pdf](Jung_2026_exact-deficiency-jumps-counterexamples-biocontrol-chemical.pdf) | 149,438 | `f1e335d042837b28d9f1a14ceba68c8ab7e9a5c6ea1ca2a366a830c4e1f4fc95` | [Zenodo](https://zenodo.org/records/25610067/files/Jung_2026_exact-deficiency-jumps-counterexamples-biocontrol-chemical.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BiocontrolCrnDeficiency.lean`: `'BiocontrolCrnDeficiency.theoremC3_O2_and_combined_disproof' does not depend on any axioms`
- `audit_biocontrol_crn_independent.py` (-ISB, -ISBO): `OVERALL_STATUS: PASS (6/6 PILLARS)`
- `verify_biocontrol_crn.py` (-ISB, -ISBO): `OVERALL_STATUS: PASS (7/7 PILLARS)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25610067](https://doi.org/10.5281/zenodo.25610067) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579046](https://doi.org/10.5281/zenodo.25579046) |

## Cite

```bibtex
@misc{jung25579045,
  author = {Jung, Henry Chan},
  title = {Exact Deficiency Jumps and Counterexamples for Biocontrol Chemical Reaction Networks},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25610067}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
