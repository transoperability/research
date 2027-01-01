# Noncommutative Sprout Sequences for Record Compositions, Global S-/R-Integrality, and Four Closed-Form Families for [h_lambda] (2n)! A_n

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25618944](https://doi.org/10.5281/zenodo.25618944) · [All versions: 10.5281/zenodo.25558627](https://doi.org/10.5281/zenodo.25558627) · [Zenodo record](https://zenodo.org/records/25618944)

**Keywords:** sprout symmetric functions, noncommutative symmetric functions, record compositions, alternating permutations, h-positivity, 2-adic divisibility, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Amdeberhan, Shareshian, and Stanley (arXiv:2605.27828v1) prove that the number of alternating permutations w ∈ 𝔄_(2n) with given record partition rp(ŵ) = λ equals |[p_(λ)] (2n)! A_(n)| (Theorem 3.2) and ask whether this result refines to record compositions via noncommutative symmetric functions, as well as how to understand the h-expansion of (2n)! A_(n) (Section 5). The record-composition refinement, canonical lift, and global S-/R-integrality—together with the failure of noncommutative S- and R-positivity from n = 4 onward (witnessed by [S_((1, 2, 1))] 8! A₄ = −8, [R_((1, 2, 1))] 8! A₄ = −7)—were proved by Chen, Mogielnicki, and Ono (arXiv:2607.12873); Theorems 1–2 below restate that lift in right-multiplicative noncommutative ODE form. Our new results are Theorems 3–7. We further identify a sharp n = 8 phase transition where noncommutative 4^(n − ℓ(β)) divisibility first breaks in the S_(β)-basis before being restored by commutative projection (Theorem 3), and prove that the alternative Φ_(α)-lift loses even S-integrality at n = 4 (Theorem 4). On the commutative side, we prove that 4^(n − ℓ(λ)) divides [h_(λ)] (2n)! A_(n) for every n ≥ 1 and every λ ⊢ n with an exact modulo-2 congruence and sixth-root-of-unity generating function (Theorem 5), and we establish four unconditional closed-form families covering all two-column, single-3, two-3, and single-4 partitions (Theorems 6–7).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| noncommutative-sprout-record-compositions-reproduction-1.0.1.zip |  | `dc91abc3ea515e20df30f9768f01e26fbaa210efd488385b9c3eaf0bfab9f302` | [Zenodo](https://zenodo.org/records/25618944/files/noncommutative-sprout-record-compositions-reproduction-1.0.1.zip?download=1) |
| Jung_2026_noncommutative-sprout-record-compositions.pdf |  | `af9d66a8dcc9cb1cfab16ed44743be9b89f5c12d2778b7a376e9e61e2af18fc3` | [Zenodo](https://zenodo.org/records/25618944/files/Jung_2026_noncommutative-sprout-record-compositions.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `code`, `lean`, `paper.tex`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_s_integrality_and_4col.c` (-O0, -O3): `SPROUT_ADDENDUM_C99: ALL_PASSED`
- `verify_stanley_2605_sprout.c` (-O0, -O3): `ALL PASS`
- `SproutSIntegralityAnd4Col.lean`: `'SproutSIntegrality4Col.thm10_poly33_poly4_grid_slice' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `Stanley2605SproutNcSymHExp.lean`: `'Stanley2605Sprout.thm2_reduced_specialization_a_n' does not depend on any axioms`
- `check_record_compositions.py` (-ISB, -ISBO): `n 5 alt 50521 E 50521 compositions 16 mismatch 0`
- `verify_s_integrality_and_4col.py` (-ISB, -ISBO): `SPROUT_ADDENDUM_PYTHON: ALL_PASSED`
- `verify_stanley_2605_sprout.py` (-ISB, -ISBO): `ALL PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25618944](https://doi.org/10.5281/zenodo.25618944) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25558628](https://doi.org/10.5281/zenodo.25558628) |

## Cite

```bibtex
@misc{jung25558627,
  author = {Jung, Henry Chan},
  title = {Noncommutative Sprout Sequences for Record Compositions, Global S-/R-Integrality, and Four Closed-Form Families for [h_lambda] (2n)! A_n},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618944}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
