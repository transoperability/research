# Universal k-Generator Pairwise-Product Frobenius Windows via CRT Complementation Symmetry

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25624672](https://doi.org/10.5281/zenodo.25624672) · [All versions: 10.5281/zenodo.25624671](https://doi.org/10.5281/zenodo.25624671) · [Zenodo record](https://zenodo.org/records/25624672)

**Keywords:** Frobenius problem, Chinese Remainder Theorem, bounded multiplicities, k-generator semigroup, jump-peel, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-generator semigroup

## Abstract

Previous bounded-multiplicity Frobenius window theorems treated two coprime generators (k = 2) and pairwise-scaled triples (k = 3) separately. We unify all dimensions k ≥ 2 in a single master theorem. Let p₁, …, p_(k) ≥ 2 be pairwise coprime integers, set M = _=1^k p_ and a_(j) = M/p_(j) for 1 ≤ j ≤ k, and define the classical unbounded conductor G_k = (k - 1)M - ∑_j=1^k a_j + 1. Note that gcd (a₁, …, a_(k)) = 1, yet every proper subset of generators shares a nontrivial factor and therefore cannot span all residue classes modulo M. For any finite multiset D_0 = _j=1^k [a_j]^n_j with total capacity C_0 = ∑_j=1^k n_j a_j, we prove that if n_(j) ≥ p_(j) − 1 for every j and C₀ ≥ 2G_(k), then every integer x ∈ {G_(k), G_(k) + 1, …, C₀ − G_(k)} belongs to the bounded subset-sum set 𝒮₀, with an explicit O(k) constructive witness obtained via Chinese Remainder Theorem (CRT) lifting and greedy quotient packing. Both the lower bound (t ≥ 0) and the upper bound (t ≤ E) drop out of the same one-line inequality via the complementation identity C₀ = x₀ + EM + y₀. As a corollary, multi-slot full-suffix jump-peel attains zero gap in O(k) time whenever d₀^(req) = m_(r) − A ∈ [G_(k), C₀ − G_(k)]. Finally, we prove exact sharpness for all k ≥ 2: G_(k) − 1 ∉ 𝒮₀ always, and dropping any single n_(j) to p_(j) − 2 forbids every x ∈ [G_(k), C₀ − G_(k)] with canonical residue i_(0, j)(x) = p_(j) − 1. A pure-integer dual-mode verifier checks 17 assertions across k ∈ {2, 3, 4, 5} covering 137 interior integers and endpoints with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-k-generator-pairwise-product-frobenius-reproduction-1.0.0.zip | 160,701 | `76b223bc2f3046e1327d7b1ca4f0f7479085be8bd3bd7ad4908aa239d86a10d9` | [Zenodo](https://zenodo.org/records/25624672/files/universal-k-generator-pairwise-product-frobenius-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_universal-k-generator-pairwise-product-frobenius.pdf](Jung_2026_universal-k-generator-pairwise-product-frobenius.pdf) | 154,078 | `735fc471c20d51536ccd4d5ef76b365d67369fa4da4cf968916d6b685543acd6` | [Zenodo](https://zenodo.org/records/25624672/files/Jung_2026_universal-k-generator-pairwise-product-frobenius.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq31.py` (-ISB, -ISBO): `SUMMARY PASSED=17 FAILED=0 FROB_CASES=6 WIN_INTS=137 JP_ZERO_GAP=6 SHARP_HOLES=5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624672](https://doi.org/10.5281/zenodo.25624672) |

## Cite

```bibtex
@misc{jung25624671,
  author = {Jung, Henry Chan},
  title = {Universal k-Generator Pairwise-Product Frobenius Windows via CRT Complementation Symmetry},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25624672}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
