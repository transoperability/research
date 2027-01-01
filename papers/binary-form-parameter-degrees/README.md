# A cubic degree bound with constant 3 for binary form parameters

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25742962](https://doi.org/10.5281/zenodo.25742962) · [All versions: 10.5281/zenodo.25642656](https://doi.org/10.5281/zenodo.25642656) · [Zenodo record](https://zenodo.org/records/25742962)

**Keywords:** binary forms, homogeneous system of parameters, invariant theory, Frobenius number, additive combinatorics, effective degree bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let C_(n) be the least positive integer such that every list of n − 2 invariant degrees, all at least C_(n), passing the universal-denominator divisibility test U_(n)(t) ∣ ∏_(i)(1 − t^(d_(i))) is the degree list of a homogeneous system of parameters (hsop) for binary forms of degree n. Recently, Bing Han (arXiv:2612.40990v1, 24 December 2026) established the first effective cubic upper bound C_(n) ≤ 4n³ (Theorem A) and quadratic lower bounds liminf_(n even)C_(n)/n² ≥ 1/8 and liminf_(n odd)C_(n)/n² ≥ 1/12 (Theorem B). Building directly on Han’s framework, we sharpen both sides. First, spending 8/15 of the unused unit budget in the averaging step of Han’s Lemma 2.3 via the shifted weights c₁ = 1, c₂ = 2/3, c₃ = 1/3, c₄ = 3/10, and c_(j) = 1/j for j ≥ 5, we show that every surviving index j ≥ 2 is a sum of three (rather than four) elements of the surviving set U below j. Feeding this three-summand representation into Han’s ordered-pair test (Lemma 2.6) and tracking the per-label degrees directly yields need (n) = 3n³ − 9n² − 6n + 25 for every n ≥ 6, hence C_(n) ≤ 3n³ − 9n² − 6n + 25 < 3n(n − 1)(n − 2) for n ≥ 6 (and d ≥ 3n(n − 1)(n − 2) for n ≥ 5, d ≥ 3n³ for n ≥ 3): the leading constant drops from 4 to 3. Second, applying Han’s own even-order residue and run-expansion method (proof of Theorem 2.9) together with the classical Frobenius formula for three consecutive integers (Brauer 1942; Roberts 1956), we prove liminf_(n odd)C_(n)/n² ≥ 1/8 and liminf_(n ≡ 1 (mod 4))C_(n)/n² ≥ 5/36. Numerical evaluation of the exact optimum of Han’s odd construction up to h = 1200 indicates that the true limit of the construction is 1/8 along n ≡ 3 (mod 4) and appears to be 1/6 along n ≡ 1 (mod 4). Finally, the same construction yields C₁₁ > 4, C₁₃ > 16, C₁₅ > 8, C₁₇ > 24, C₁₉ > 24, C₂₁ > 48, C₂₃ > 36, and C₂₅ > 80, each matching the exact best value of Han’s construction. All numerical claims are checked independently by exact integer Python and C99 verifiers with identical outputs, and the arithmetic inequalities were checked in Lean 4 in an earlier run (data/lean_prior_run_output.txt, not re-executed during packaging).

Open question. The true asymptotic growth of C_(n) between order n² and order n³ remains open, as does the exact value of C₉ (between Han’s C₈ = 7 and our bound C₁₁ > 4). Start here. Inspect the binding-modulus tables in data/odd_lower_check_output.txt (column “Binding t”, where t/p clusters near 1/3 for n ≡ 1 (mod 4) and near 1/2 for n ≡ 3 (mod 4)) to characterize the gap distribution near p²/3 for t ∈ [p/3, p/2], …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_binary-form-parameter-degrees.pdf |  | `18d6272e94284dff8f4f1d86900d972251715907de5ab97bcfb415611f77a1e3` | [Zenodo](https://zenodo.org/records/25742962/files/Jung_2026_binary-form-parameter-degrees.pdf?download=1) |
| binary-form-parameter-degrees-reproduction-1.0.4.zip |  | `8a253d1496f5d485679fb2d33000cab9c980e4b00742f4750b0b104dd3d5cbdb` | [Zenodo](https://zenodo.org/records/25742962/files/binary-form-parameter-degrees-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `data`, `formal`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `han_binary_form_hsop.lean`: `'HanBinaryFormHsop.T10_explicit_small_odd_witnesses' does not depend on any axioms`
- `lean_hypothesis_check.lean`: `compiled, no output`
- `verify_han_binary_form_hsop_c99.c` (-O0, -O3): `STATUS=ALL_PASS`
- `cutoff_check.py` (-ISB, -ISBO): `STATUS=PASS (n=3..400)`
- `odd_lower_check.py` (-ISB, -ISBO): `STATUS=PASS`
- `three_summand_check.py` (-ISB, -ISBO): `STATUS=PASS`
- `verify_han_binary_form_hsop.py` (-ISB, -ISBO): `STATUS=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25742962](https://doi.org/10.5281/zenodo.25742962) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25700306](https://doi.org/10.5281/zenodo.25700306) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25676845](https://doi.org/10.5281/zenodo.25676845) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25671384](https://doi.org/10.5281/zenodo.25671384) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25642657](https://doi.org/10.5281/zenodo.25642657) |

## Cite

```bibtex
@misc{jung25642656,
  author = {Jung, Henry Chan},
  title = {A cubic degree bound with constant 3 for binary form parameters},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25742962}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
