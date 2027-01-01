# How large must the degrees of a system of parameters for binary forms be? A cubic bound with constant 3

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25642657](https://doi.org/10.5281/zenodo.25642657) · [All versions: 10.5281/zenodo.25642656](https://doi.org/10.5281/zenodo.25642656) · [Zenodo record](https://zenodo.org/records/25642657)

**Keywords:** binary forms, homogeneous system of parameters, invariant theory, Frobenius number, additive combinatorics, effective degree bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let C_(n) denote the smallest integer such that every collection of invariants of binary forms of degree n with all degrees at least C_(n) that admits a homogeneous system of parameters (hsop) actually contains one, equivalently the effective degree threshold in the conjecture of Brouwer, Draisma, and Popoviciu. Recently, Bing Han (arXiv:2612.40990v1, 24 December 2026) established the first effective cubic upper bound C_(n) ≤ 4n³ (Theorem A) and quadratic lower bounds liminf_(n even)C_(n)/n² ≥ 1/8 and liminf_(n odd)C_(n)/n² ≥ 1/12 (Theorem B). Building directly on Han’s framework, we sharpen both sides. First, replacing Han’s harmonic weights 1/j in the averaging step of his Lemma 2.3 by the shifted weights c₁ = 1, c₂ = 2/3, c₃ = 1/3, c₄ = 3/10, and c_(j) = 1/j for j ≥ 5, we show that every surviving index j ≥ 2 is a sum of three (rather than four) elements of the surviving set U below j. All 810,170 admissible subsets U ⊆ [0, m] for m ≤ 22 satisfy this property (whereas U = {0, 1, 4} fails under the 1/j weights). Feeding the three-summand representation into Han’s ordered-pair test (Lemma 2.6) and tracking the per-label degrees directly yields the pointwise cutoff d ≥ 3n(n − 1)(n − 2) for n ≥ 5 (and d ≥ 3n³ for n ≥ 3), so C_(n) ≤ 3n(n − 1)(n − 2) for n ≥ 5: the leading constant drops from 4 to 3. Second, applying Han’s own even-order residue and run-expansion method (proof of Theorem 2.9) together with the classical Frobenius formula for three consecutive integers (Brauer 1942; Roberts 1956), we prove liminf_(n odd)C_(n)/n² ≥ 1/8 and liminf_(n ≡ 1 (mod 4))C_(n)/n² ≥ 5/36. Numerical evaluation of the exact optimum of Han’s odd construction up to h = 1200 indicates that the true limit of the construction is 1/8 along n ≡ 3 (mod 4) and appears to be 1/6 along n ≡ 1 (mod 4). Finally, the same construction yields C₁₁ > 4, C₁₃ > 16, C₁₅ > 8, C₁₇ > 24, C₁₉ > 24, C₂₁ > 48, C₂₃ > 36, and C₂₅ > 80, each matching the exact best value of Han’s construction. All numerical claims are checked independently by exact integer Python and C99 verifiers with identical outputs, and the arithmetic inequalities are also checked in Lean 4.

Open question. The true asymptotic growth of C_(n) between order n² and order n³ remains open, as does the exact value of C₉. Start here. Inspect the binding-modulus tables in data/odd_lower_check_output.txt (column “Binding t”) to characterize the gap distribution near p²/3 for t ∈ [p/3, p/2], and then test whether the same Frobenius-residue analysis yields an improved …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_binary-form-parameter-degrees.pdf](Jung_2026_binary-form-parameter-degrees.pdf) | 111,732 | `abe912de3972ff73c35e2e0c05802360caab2a68696842c013a29cc2afb1a65a` | [Zenodo](https://zenodo.org/records/25642657/files/Jung_2026_binary-form-parameter-degrees.pdf?download=1) |
| binary-form-parameter-degrees-reproduction-1.0.0.zip | 153,032 | `39ed2e08dfcf5f523b9ce98408a9ed57a63a6b28646581959b8740cf6106ffc0` | [Zenodo](https://zenodo.org/records/25642657/files/binary-form-parameter-degrees-reproduction-1.0.0.zip?download=1) |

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
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25642657](https://doi.org/10.5281/zenodo.25642657) |

## Cite

```bibtex
@misc{jung25642656,
  author = {Jung, Henry Chan},
  title = {How large must the degrees of a system of parameters for binary forms be? A cubic bound with constant 3},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25642657}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
