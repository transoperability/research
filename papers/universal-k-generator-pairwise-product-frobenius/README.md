# Universal k-Generator Pairwise-Product Frobenius Windows via CRT Complementation Symmetry

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25830039](https://doi.org/10.5281/zenodo.25830039) · [All versions: 10.5281/zenodo.25624671](https://doi.org/10.5281/zenodo.25624671) · [Zenodo record](https://zenodo.org/records/25830039)

**Keywords:** Frobenius problem, Chinese Remainder Theorem, bounded multiplicities, k-generator semigroup, jump-peel, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-generator semigroup

## Abstract

Previous bounded-multiplicity Frobenius window theorems treated two coprime generators (k = 2) and pairwise-scaled triples (k = 3) separately. We unify all dimensions k ≥ 2 in a single master theorem and give an exact membership characterization inside the window for arbitrary multiplicities. Let p₁, …, p_(k) ≥ 2 be pairwise coprime integers, set M = _=1^k p_ and a_(j) = M/p_(j) for 1 ≤ j ≤ k, and define G_k = (k - 1)M - ∑_j=1^k a_j + 1. Although gcd (a₁, …, a_(k)) = 1, every proper subset of generators shares a nontrivial factor and therefore cannot span all residue classes modulo M. For any finite multiset D_0 = _j=1^k [a_j]^n_j with total capacity C_0 = ∑_j=1^k n_j a_j and subset-sum set 𝒮₀, we prove that an integer x ∈ [G_(k), C₀ − G_(k)] belongs to 𝒮₀ if and only if its unique canonical residues satisfy i_(0, j)(x) ≤ n_(j) for every 1 ≤ j ≤ k. Consequently, when n_(j) ≥ p_(j) − 1 for every j and C₀ ≥ 2G_(k) (window nonemptiness), every integer x ∈ {G_(k), G_(k) + 1, …, C₀ − G_(k)} lies in 𝒮₀, with an explicit O(k) constructive witness (assuming unit-cost arithmetic with precomputed a_(j)⁻¹ mod p_(j)) obtained via Chinese Remainder Theorem (CRT) lifting and greedy quotient packing. Both the lower bound (t ≥ 0) and the upper bound (t ≤ E) drop out of the same one-line inequality via the complementation identity C₀ = x₀ + EM + y₀. As a corollary, once a suffix load A is realized within ℱ_(r)(k) (at most one pivot inside S₁ = D₁ ⊔ … ⊔ D_(L − 1)), multi-slot full-suffix jump-peel attains zero gap with an O(k) outer-slot construction whenever d₀^(req) = m_(r) − A ∈ [G_(k), C₀ − G_(k)] (deciding the suffix realization itself is not claimed to be O(k)). Finally, we prove exact sharpness and window maximality for all k ≥ 2: neither G_(k) − 1 nor C₀ − G_(k) + 1 lies in 𝒮₀, and dropping any single n_(j) to p_(j) − 2 forbids every x ∈ [G_(k), C₀ − G_(k)] with i_(0, j)(x) = p_(j) − 1 (such an x is guaranteed whenever C₀ − 2G_(k) ≥ p_(j) − 1; at minimal counts the window may contain no such x and hence no hole). In addition, we establish the global membership characterization via canonical residues, note the induced Apéry-set complementation symmetry, and prove exact window density (Corollary): every block W of M consecutive integers inside [G_(k), C₀ − G_(k)] contains exactly _j=1^k min(n_j + 1, p_j) representable integers for arbitrary n_(j) ≥ 0. Two pure-integer dual-mode verifiers pass with zero failures: the main verifier passes 23 checks across k ∈ {2, 3, 4, 5} (134 exhaustive interior integers, 3 endpoints at k = 5, 6 jump-peel witnesses, 5 sharpness checks, 3 exact-characterization checks, and 3 maximality checks), and the window-density verifier checks all 447 length-M windows across 7 non-vacuous (p, n) cases covering k ∈ {2, 3, 4} (including deficient multiplicities).

Open question. Canonical representative excess for non-product coprime k-tuples. For general coprime generators without the product structure a_(j) = M/p_(j), define the excess of the maximum minimal canonical representative sum (ranging over a complete residue system modulo M, i.e., the Apéry set Ap (S; M)) over G + M − 1, where G is the unbounded conductor and M is a chosen positive element of the semigroup [cited in the paper]. Determining how this excess controls sufficient multiplicities (n₁, …, n_(k)) …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-k-generator-pairwise-product-frobenius-reproduction-1.0.4.zip |  | `1c0d39515cc222ecbf52cc6f4dcb1c57d14d16e846182283d34af79de3affd7d` | [Zenodo](https://zenodo.org/records/25830039/files/universal-k-generator-pairwise-product-frobenius-reproduction-1.0.4.zip?download=1) |
| Jung_2026_universal-k-generator-pairwise-product-frobenius.pdf |  | `4f3ef6f6c58530d5379e5249ade996730abc0a19aaa795821c695ee6297cf141` | [Zenodo](https://zenodo.org/records/25830039/files/Jung_2026_universal-k-generator-pairwise-product-frobenius.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_frobenius_windows.py` (-ISB, -ISBO): `SUMMARY PASSED=23 FAILED=0 FROB_CASES=6 WIN_INTS_EXH=134 WIN_INTS_K5=3 JP_ZERO_GAP=6 SHARP_HOLES=5 CHAR_CASES=3 MAX_CHEC`
- `verify_window_density.py` (-ISB, -ISBO): `STATUS: PASS CASES=7 WINDOWS=447 MISMATCHES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-31 | [10.5281/zenodo.25830039](https://doi.org/10.5281/zenodo.25830039) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25680916](https://doi.org/10.5281/zenodo.25680916) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25676235](https://doi.org/10.5281/zenodo.25676235) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25669147](https://doi.org/10.5281/zenodo.25669147) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624672](https://doi.org/10.5281/zenodo.25624672) |

## Cite

```bibtex
@misc{jung25624671,
  author = {Jung, Henry Chan},
  title = {Universal k-Generator Pairwise-Product Frobenius Windows via CRT Complementation Symmetry},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25830039}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
