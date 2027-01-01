# All-n Conserved-Pool Chiral Amplification Envelope Hierarchy: Exact n=3 Ceiling and Fixed-m Theta(n/ln n) Escape

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25645651](https://doi.org/10.5281/zenodo.25645651) · [All versions: 10.5281/zenodo.25604430](https://doi.org/10.5281/zenodo.25604430) · [Zenodo record](https://zenodo.org/records/25645651)

**Keywords:** chiral amplification, nonlinear effects, conserved pool, sum of squares, asymptotic scaling, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Why does a dimeric (n = 2) homochiral-reservoir upper envelope barely exceed 1.03 against a 3% racemic background, whereas higher-order (n ≥ 4) conserved-pool envelope functions exhibit substantially larger background headroom? Motivated by the nonlinear-effect literature of Kagan and co-workers, Blackmond, Soai, and Geiger et al., we analyze a conserved-pool upper-envelope function R_(n)(z; X₀, m) from n = 2 through n = 3, 4 to all n → ∞ (explicitly distinct from Kagan’s ML_(n) kinetic models, in which heterochiral ML₃ species are themselves chiral). The cleared-denominator polynomial identities and sign lemmas behind the theorems are formalized in pure-Init Lean 4 (12 lemmas in the all-n addendum, bundled verbatim and not re-run in this build container; the envelope derivation, the n = 4 witness values, the corner case, and the Θ conclusion are proved in the text and are not part of the Lean formalization), and the numerical brackets are verified by zero-float pure-Fraction Python arithmetic (2,363/2,363 checks, adversarial rejection 3/3). First, revisiting the n = 2 wall R_max^(2) = (4 + 3√(2))/8 ≈ 1.030330 (α_min^(2) = 12√(2) - 16 ≈ 97.0563%), we prove via a calculus-free, two-stage sum-of-squares (SOS) collapse over Z[√(3)] the exact global n = 3 envelope ceiling R_max^(3) = (3 + 2√(3))/6 ≈ 1.077350 at z_* = (4√(3) - 3)/13 ≈ 0.302169, lowering the envelope threshold to α_min^(3) = 4√(3) - 6 ≈ 92.8203% (2.55× larger background headroom). Second, for n = 4, exact rational lower-bound witnesses establish R₄ > 1.146997 for linear inhibition (m = 1, α_(min) ≤ 87.185%) and R₄ > 1.238078 for balanced R₂S₂ inhibition (m = 2, headroom ≥ 23.807%, ≥ 7.84× the n = 2 wall, α_(min) ≤ 80.771%). Third, for every fixed integer inhibition exponent m ≥ 1, we prove the all-n asymptotic law R_(max)^((n, m)) = Θ(n/ln n) as n → ∞ (non-uniform in m), showing how higher-order oligomerization overcomes the n = 2 envelope wall.

Open question. Exact n = 4 SOS ceilings: Does the balanced n = 4, m = 2 envelope admit a closed-form algebraic ceiling over a low-degree number field analogous to Z[√(2)] (n = 2) and Z[√(3)] (n = 3), determining how close the witness 1.2380785223 is to the global supremum?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_all-n-kagan-chiral-hierarchy.pdf](Jung_2026_all-n-kagan-chiral-hierarchy.pdf) | 143,904 | `b3ec38effadf243e2ffbd765598a13224f0f799d112fb0ecc2d78c4fd9d6b3d9` | [Zenodo](https://zenodo.org/records/25645651/files/Jung_2026_all-n-kagan-chiral-hierarchy.pdf?download=1) |
| all-n-kagan-chiral-hierarchy-reproduction-1.0.4.zip | 198,363 | `a35b548927a57efb236d1079c0de6b93da28b2cf1e04707f404eeb5730583598` | [Zenodo](https://zenodo.org/records/25645651/files/all-n-kagan-chiral-hierarchy-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AllNKaganOligomerChiralCeilingAddendum.lean`: `'AllNKaganOligomerChiralCeilingAddendum.concrete_dimer_trimer_tetramer_hierarchy' does not depend on any axioms`
- `MonomerDimerPhaseCeilings.lean`: `compiled, no output`
- `verify_monomer_dimer.c` (-O0, -O3): `C_VERIFY_STATUS=PASS alet_checks=26 ceil_checks=100 wit_checks=17 mon_checks=20 fails=0`
- `verify_all_n_kagan_oligomer_chiral_ceiling_addendum.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`
- `verify_ml4_refined_witnesses.py` (-ISB, -ISBO): `ML4_REFINED_WITNESS_STATUS=PASS checks=6`
- `verify_monomer_dimer.py` (-ISB, -ISBO): `PY_VERIFY_STATUS=PASS positive_checks=162 negative_checks=30 examined=192 EXPECTED=192`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25645651](https://doi.org/10.5281/zenodo.25645651) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25643001](https://doi.org/10.5281/zenodo.25643001) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25604431](https://doi.org/10.5281/zenodo.25604431) |

## Cite

```bibtex
@misc{jung25604430,
  author = {Jung, Henry Chan},
  title = {All-n Conserved-Pool Chiral Amplification Envelope Hierarchy: Exact n=3 Ceiling and Fixed-m Theta(n/ln n) Escape},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25645651}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
