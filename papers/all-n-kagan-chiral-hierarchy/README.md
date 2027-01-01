# Fixed-m Chiral Amplification Envelopes from the Exact n=3 Ceiling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.23 · 2026-12-31 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25830185](https://doi.org/10.5281/zenodo.25830185) · [All versions: 10.5281/zenodo.25604430](https://doi.org/10.5281/zenodo.25604430) · [Zenodo record](https://zenodo.org/records/25830185)

**Keywords:** chiral amplification, nonlinear effects, conserved pool, sum of squares, asymptotic scaling, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Why does a dimeric (n = 2) homochiral-reservoir upper envelope barely exceed 1.03 (envelope headroom h₂:= R_(max)⁽²⁾ − 1 ≈ 3.03%; selectivity complement 1 − α_(min)⁽²⁾ ≈ 2.94%), whereas higher-order (n ≥ 4) conserved-pool envelope functions exhibit substantially larger headroom? Motivated by Frank’s autocatalysis-with-mutual-antagonism model and the nonlinear-effect literature of Kagan and co-workers, Blackmond, Soai, and Geiger et al., we analyze a conserved-pool upper-envelope function R_(n)(z; X₀, m) from n = 2 through n = 3, 4 to all n → ∞ (explicitly distinct from Kagan’s ML_(n) kinetic models, in which heterochiral ML₃ species are themselves chiral). The cleared-denominator polynomial identities and sign lemmas behind the theorems are formalized in pure-Init Lean 4 (12 lemmas in the all-n addendum, bundled verbatim and not re-run for this version; the envelope derivation, the n = 4 witness values, the corner case, Theorem 5.2, Theorem 5.3 (the global upper bound and Θ(n) threshold), Proposition 6.1 (uniform scaling through the transition), Proposition 6.2 (second-order expansion through the transition), and Proposition 6.3 (the next term in the transition window) are proved in the text and are not part of the Lean formalization), and the numerical brackets are verified by zero-float pure-Fraction Python arithmetic (2,363/2,363 checks, adversarial rejection 3/3). First, revisiting the n = 2 wall R_max^(2) = (4 + 3√(2))/8 ≈ 1.030330 (α_min^(2) = 12√(2) - 16 ≈ 97.0563%), we prove via a calculus-free, two-stage sum-of-squares (SOS) collapse over Z[√(3)] the exact global n = 3 envelope ceiling R_max^(3) = (3 + 2√(3))/6 ≈ 1.077350 at z_* = (4√(3) - 3)/13 ≈ 0.302169, lowering the envelope threshold to α_min^(3) = 4√(3) - 6 ≈ 92.8203% (2.55× larger envelope headroom h₃ = 7.735%; selectivity complement 1 − α_(min)⁽³⁾ = 7.180%). Second, for n = 4, refined exact rational lower-bound witnesses establish R₄ > 1.1469974 for linear inhibition (m = 1, α_(min) ≤ 87.1842%) and R₄ > 1.2380785 for balanced R₂S₂ inhibition (m = 2, headroom h ≥ 23.8078%, ≥ 7.8495× the n = 2 wall; selectivity complement 1 − α_(min) ≥ 19.2296%, 6.53×; α_(min) ≤ 80.7704%). Third, for every fixed integer inhibition exponent m ≥ 1, we prove the second-order all-n asymptotic expansion R_(max)^((n, m)) = n/(ln n + ln ln n + 1 + ln 2 + o(1)) as n → ∞ (non-uniform in m; in particular lim_(n → ∞)R_(max)^((n, m))(ln n)/n = 1), prove the global upper bound R_(max)^((n, m)) < n (sharp as m → ∞, sup_(m)R_(max)^((n, m)) = n) for every n ≥ 2 and m ≥ 1, and prove that the least order of m(n) yielding R_(max)^((n, m)) = Θ(n) is n²ln n, showing how higher-order oligomerization overcomes the n = 2 envelope wall. Through the whole transition, R_(max)^((n, m)) = (1 + o(1))/e_(*) for m = o(n²ln n) (where me_(*)² + ne_(*) = ln n), R_max^(n,m)/n→√() (1/√()) for m ∼ κn²ln n, and R_(max)^((n, m))/n → 1 above that scale.

Open question. Exact n = 4 SOS ceilings: Can eliminating z and X₀ from the critical-point equations of the balanced n = 4, m = 2 envelope certify the global maximum and establish the minimal polynomial of its exact ceiling (analogous to Z[√(2)] at n = 2 and Z[√(3)] at n = 3), determining how close the refined witness 1.2380785510 is to the global supremum? Unlike n = 3, where P₃ and Q₃ are both linear in z so substituting X_0^* = 1/√(3) makes the two denominator factors identically proportional over Z[√(3)], …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| all-n-kagan-chiral-hierarchy-reproduction-1.0.23.zip |  | `7e199ed821c29e00e5df19b3ba473cf97b73059e80deca7e87d9acb6792627e5` | [Zenodo](https://zenodo.org/records/25830185/files/all-n-kagan-chiral-hierarchy-reproduction-1.0.23.zip?download=1) |
| Jung_2026_all-n-kagan-chiral-hierarchy.pdf |  | `2feeaf6e66ed9bca3c6294f5ea310cf2687957f511c7744c57aeb083e014b76d` | [Zenodo](https://zenodo.org/records/25830185/files/Jung_2026_all-n-kagan-chiral-hierarchy.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AllNKaganOligomerChiralCeilingAddendum.lean`: `'AllNKaganOligomerChiralCeilingAddendum.concrete_dimer_trimer_tetramer_hierarchy' does not depend on any axioms`
- `MonomerDimerPhaseCeilings.lean`: `compiled, no output`
- `verify_monomer_dimer.c` (-O0, -O3): `C_VERIFY_STATUS=PASS alet_checks=26 ceil_checks=100 wit_checks=17 mon_checks=20 fails=0`
- `estimate_envelope_maxima.py` (-ISB, -ISBO): `ESTIMATE_STATUS=OK`
- `verify_all_n_kagan_oligomer_chiral_ceiling_addendum.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`
- `verify_ml4_refined_witnesses.py` (-ISB, -ISBO): `ML4_REFINED_WITNESS_STATUS=PASS checks=10`
- `verify_monomer_dimer.py` (-ISB, -ISBO): `PY_VERIFY_STATUS=PASS positive_checks=162 negative_checks=30 examined=192 EXPECTED=192`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.23 | 2026-12-31 | [10.5281/zenodo.25830185](https://doi.org/10.5281/zenodo.25830185) |
| 1.0.22 | 2026-12-31 | [10.5281/zenodo.25824750](https://doi.org/10.5281/zenodo.25824750) |
| 1.0.21 | 2026-12-31 | [10.5281/zenodo.25813420](https://doi.org/10.5281/zenodo.25813420) |
| 1.0.20 | 2026-12-31 | [10.5281/zenodo.25800214](https://doi.org/10.5281/zenodo.25800214) |
| 1.0.19 | 2026-12-30 | [10.5281/zenodo.25791483](https://doi.org/10.5281/zenodo.25791483) |
| 1.0.18 | 2026-12-30 | [10.5281/zenodo.25784585](https://doi.org/10.5281/zenodo.25784585) |
| 1.0.17 | 2026-12-30 | [10.5281/zenodo.25779866](https://doi.org/10.5281/zenodo.25779866) |
| 1.0.16 | 2026-12-30 | [10.5281/zenodo.25774345](https://doi.org/10.5281/zenodo.25774345) |
| 1.0.15 | 2026-12-30 | [10.5281/zenodo.25770252](https://doi.org/10.5281/zenodo.25770252) |
| 1.0.14 | 2026-12-30 | [10.5281/zenodo.25757849](https://doi.org/10.5281/zenodo.25757849) |
| 1.0.13 | 2026-12-29 | [10.5281/zenodo.25748040](https://doi.org/10.5281/zenodo.25748040) |
| 1.0.12 | 2026-12-29 | [10.5281/zenodo.25741823](https://doi.org/10.5281/zenodo.25741823) |
| 1.0.11 | 2026-12-29 | [10.5281/zenodo.25728409](https://doi.org/10.5281/zenodo.25728409) |
| 1.0.10 | 2026-12-29 | [10.5281/zenodo.25721873](https://doi.org/10.5281/zenodo.25721873) |
| 1.0.9 | 2026-12-28 | [10.5281/zenodo.25710753](https://doi.org/10.5281/zenodo.25710753) |
| 1.0.8 | 2026-12-28 | [10.5281/zenodo.25703717](https://doi.org/10.5281/zenodo.25703717) |
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25700830](https://doi.org/10.5281/zenodo.25700830) |
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25683136](https://doi.org/10.5281/zenodo.25683136) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25671678](https://doi.org/10.5281/zenodo.25671678) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25645651](https://doi.org/10.5281/zenodo.25645651) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25643001](https://doi.org/10.5281/zenodo.25643001) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25604431](https://doi.org/10.5281/zenodo.25604431) |

## Cite

```bibtex
@misc{jung25604430,
  author = {Jung, Henry Chan},
  title = {Fixed-m Chiral Amplification Envelopes from the Exact n=3 Ceiling},
  year = {2026},
  version = {1.0.23},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25830185}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
