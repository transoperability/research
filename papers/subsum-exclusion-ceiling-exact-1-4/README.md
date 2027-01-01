# The Subsum-Exclusion Ceiling, a ⌊ k^2 / 4 ⌋ Bound for Height-2 Symmetric Apéry Sets Generated at Height One, and Super-Linear Non-Multiplicity Excess for All d ≥ 15

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25669628](https://doi.org/10.5281/zenodo.25669628) · [All versions: 10.5281/zenodo.25621337](https://doi.org/10.5281/zenodo.25621337) · [Zenodo record](https://zenodo.org/records/25669628)

**Keywords:** numerical semigroups, Apery set, Cohen-Macaulay type, embedding dimension, subsum exclusion, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let S ⊆ ℕ be a numerical semigroup, m ∈ G(S) a minimal generator (not necessarily the multiplicity), and d = d_(m)(S) the positive syzygy-box Apéry drop. We establish three structural and constructive theorems that sharpen both the upper and lower frontiers of the type-minus-embedding excess t(S) − e(S) as a function of d: 1. Unconditional Subsum-Exclusion Ceiling (): For every numerical semigroup S and every minimal generator m ∈ G(S), the zero element never lies in the paired set P of an optimal shift δ ∈ S, and every proper non-empty subsum of every minimal-generator factorization of a reducible paired partner v ∈ P_(red) must lie in the non-maximal unmatched set A_(gen) = A ∩ ⟨A₀⟩. Consequently, t(S) − e(S) ≤ |M G(S)|+|(A_(gen) + A_(gen)) A_(gen)|−|A₀|−1. Under the additional hypothesis A = A₀ this yields a short proof that t(S) − e(S) ≤ 2 when d_(m)(S) = 4, and forces any super-linear witness at d = 5 with A = A₀ to satisfy M = ∅, |A| = 4, and |A₀ + A₀| ≥ 9. The case A ≠ A₀ is not settled by the sumset count alone: σ − a₀ ≤ a fails in general (e.g. S = ⟨5, 17, 21⟩, m = 17, A = {5, 40, 45}, σ − a₀ = 4 > 3 = a). 2. Upper bound for height-2 symmetric Apéry sets generated at height 1 (): For any numerical semigroup generated at height 1, S = ⟨{m} ∪ {m + r: r ∈ R₁}⟩, whose Apéry set has height 2 and symmetric height-1 residue layer R₁ = m − R₁ of size k = |R₁|, the height-2 residue count satisfies |R₂| ≤ ⌊k²/4⌋ for both parities of k, and asymptotically |R₂| ≤ (0.2496 + o(1))k² via an additive 2-basis reduction (Remark). Thus the constant 1/4 cannot be exceeded by any height-2 symmetric Apéry construction generated at height 1; height-2 minimal generators break the |R₂| bound immediately (e.g. m = 20, R₁ = {1, 19}, |R₂| = 17) while canceling out of the excess bound t(S) − e(S) ≤ ⌊k²/4⌋ − 1 (Remark). 3. Super-Linear Non-Multiplicity Excess for All d ≥ 15 (Theorems and): Introducing a shifted-start non-multiplicity family N_(h, b)^(*) (h ≥ 4, b ≥ 4, m = (h + 1)b + 3h − 1, multiplicity m − 1 < m), we achieve d_(m) = 2h + b + 1 and exact excess t − e = hb − b − 4, strictly improving the prior non-multiplicity quadratic family N_(h, b) by +2h − 3 at every matched (h, b) and lowering the universal non-multiplicity super-linear threshold from d ≥ 18 to all d ≥ 15, with N_(4, 6)^(*) (m = 41, e = 14, t = 28, d = 15, t − e = 14 > 13) as the first non-multiplicity witness at d = 15; whether any d ≤ 14 admits one remains open (Question 3). All-K height-(0, 1, 2) lifting ℒ_(K)^(nm)(N_(h, b)^(*)) replicates these invariants across infinitely many non-multiplicity generators M = Km₀ via an exact (K − 1)-element cancellation between e and t. Finite ranges of all four theorems are independently audited by a standalone, zero-dependency pure-integer and fractions.Fraction Python verifier across 44 default (66 extended) semigroups, exhaustive symmetric height-2 checks for k ≤ 7 (k ≤ 9 extended), 4 exact ℚ-Gram rank-1 checks, and 4 falsification traps; all universal statements are proved in the text.

Open question. Closing A ≠ A₀ via |P_(red)| and the exact value of T_(max)(5): Corollary (in the paper) settles d_(m)(S) = 4 and pins down d_(m)(S) = 5 under the hypothesis A = A₀, whereas Remark (in the paper) shows that σ − a₀ ≤ a fails when A ≠ A₀. What is the sharp direct upper bound on |P_(red)| incorporating the maximality condition C − v ∈ Max_(≤_(S))Ap (S, m), and does any numerical semigroup realize t(S) − e(S) ≥ 4 at d = 5 (or is T_(max)(5) = 3)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_subsum-exclusion-ceiling-exact-1-4.pdf |  | `3eb5d91a60d3301f11b1e8bb273f3cc4471998ce815a93dd23d3b73e269a3e80` | [Zenodo](https://zenodo.org/records/25669628/files/Jung_2026_subsum-exclusion-ceiling-exact-1-4.pdf?download=1) |
| subsum-exclusion-ceiling-exact-1-4-reproduction-1.0.2.zip |  | `4e81aac3001d743e63cd0945fcefb22529f9b882b898f27046826cbddfe9a396` | [Zenodo](https://zenodo.org/records/25669628/files/subsum-exclusion-ceiling-exact-1-4-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `make_figure.py`, `verify_subsumbound.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_subsumbound.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25669628](https://doi.org/10.5281/zenodo.25669628) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25655281](https://doi.org/10.5281/zenodo.25655281) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621338](https://doi.org/10.5281/zenodo.25621338) |

## Cite

```bibtex
@misc{jung25621337,
  author = {Jung, Henry Chan},
  title = {The Subsum-Exclusion Ceiling, a ⌊ k^2 / 4 ⌋ Bound for Height-2 Symmetric Apéry Sets Generated at Height One, and Super-Linear Non-Multiplicity Excess for All d ≥ 15},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25669628}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
