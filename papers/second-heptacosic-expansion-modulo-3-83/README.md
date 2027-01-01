# The Second Heptacosic Expansion Modulo 3^(83): Sublattice Lifting of Q9(σ)^(27), Gap Closure in Q27(σ)^(26), and the First Nonzero B = 3^(17) Defect at 3^(85)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25774616](https://doi.org/10.5281/zenodo.25774616) · [All versions: 10.5281/zenodo.25541656](https://doi.org/10.5281/zenodo.25541656) · [Zenodo record](https://zenodo.org/records/25774616)

**Keywords:** 3-adic analysis, Hensel lifting, Frobenius factorization, Catalan numbers, formal power series, exact rational certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish the exact second-level heptacosic (m ≤ 27 = 3³) expansion of the Hensel power series y(σ) = γ(σ) + 27 d(σ) modulo M_(Y) = 3⁸³ = 3990838394187339929534246675572349035227, with reduced difference modulus M_(D) = 3⁸⁰ = 147808829414345923316083210206383297601. Advancing one 3-adic digit beyond the opening heptacosic layer at 3⁸² exposes three distinct structural phenomena. First, lifting the Frobenius collapse Q₃(σ)²⁷ ≡ σ⁵⁴ + 2σ⁸¹ + 2σ¹⁰⁸ (mod 3) modulo 9 leaves the support strictly confined to the 9ℤ sublattice, adding only two v₃ = 1 terms to yield Q₉(σ)²⁷ ≡ σ⁵⁴ + 6σ⁶³ + 5σ⁸¹ + 6σ⁹⁹ + 8σ¹⁰⁸ (mod 9) (5/55 nonzero inside the window [54,108]); we prove this rigidity directly via binomial reduction from Q₉ = A + 3B with A = Q₃. Second, lifting Q₉(σ)²⁶ mod 9 to Q₂₇(σ)²⁶ mod 27 closes two of the five gaps inside [52,106] ({89, 93} ↦ {18, 9} and {106} ↦ 9 at v₃ = 2), yielding 53/55 support inside [52,106] with only two gaps remaining: {81, 85}. Third, the B = 3¹⁷ = 129140163 quadratic block-shift engine exhibits exact zero defect modulo 3⁸⁴ and registers its first nonzero quadratic defect at 3⁸⁵, namely BS₁(B) − B²e₂(B) ≡ 2 ⋅ 3⁸⁴ (mod 3⁸⁵) (computed by the shift-lifting verifier; see §3 for scope). We also record the complete base block (k ∈ {366,367,368}, certified by direct series expansion) and the twin repunit tower outputs through m = 71 modulo 3⁸³ from the eval_yk_fast evaluator, isolating y_(k₁(70)) ≡ y_(k₂(70)) ≡ 2 ⋅ 3⁸² (mod 3⁸³), and note the exact next-layer support closures for Q₂₇(σ)²⁷ mod 27 (17 terms) and Q₈₁(σ)²⁶ mod 81 (56/56 on [52,107]), as well as the breaking of 3ℤ confinement in Q₈₁(σ)²⁷ mod 81 (43 terms on [54,108] with 26 non-multiples of 3 at v₃ = 3).

Open question. Support growth in Q₂₄₃(σ)²⁷ mod 243. Beyond the 43 terms verified for Q₈₁(σ)²⁷ mod 81 (where 3ℤ confinement breaks at v₃ = 3 on 26 non-multiples of 3), how does the support grow in Q₂₄₃(σ)²⁷ mod 243, and do the non-multiple-of-3 entries remain at v₃ = 3? Test: compute Q₂₄₃(σ)²⁷ mod 243 with untruncated polynomial multiplication. Falsification: any non-multiple-of-3 term changing valuation above v₃ = 3 or disappearing modulo 243.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_second-heptacosic-expansion-modulo-3-83.pdf |  | `5314a49132b1a1354d8bb49bf9cbe5f9d996e69184c75974446c29e62eac5a21` | [Zenodo](https://zenodo.org/records/25774616/files/Jung_2026_second-heptacosic-expansion-modulo-3-83.pdf?download=1) |
| second-heptacosic-expansion-modulo-3-83-reproduction-1.0.2.zip |  | `45263c720b99b2a1e0e23e8347daefeab40cd6b9cad6626f02e823321cb593c3` | [Zenodo](https://zenodo.org/records/25774616/files/second-heptacosic-expansion-modulo-3-83-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod3990838394187339929534246675572349035227_heptacosic.py` (-ISB, -ISBO): `passed=131 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25774616](https://doi.org/10.5281/zenodo.25774616) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615896](https://doi.org/10.5281/zenodo.25615896) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541657](https://doi.org/10.5281/zenodo.25541657) |

## Cite

```bibtex
@misc{jung25541656,
  author = {Jung, Henry Chan},
  title = {The Second Heptacosic Expansion Modulo 3^(83): Sublattice Lifting of Q9(σ)^(27), Gap Closure in Q27(σ)^(26), and the First Nonzero B = 3^(17) Defect at 3^(85)},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25774616}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
