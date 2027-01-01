# Bounded-Multiplicity Three-Generator Frobenius Windows for Pairwise-Scaled Triples and O(1) Zero-Gap Attainment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25624642](https://doi.org/10.5281/zenodo.25624642) · [All versions: 10.5281/zenodo.25624641](https://doi.org/10.5281/zenodo.25624641) · [Zenodo record](https://zenodo.org/records/25624642)

**Keywords:** Frobenius problem, Chinese Remainder Theorem, bounded multiplicities, subset sum, jump-peel, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Two-generator bounded-multiplicity Frobenius windows certify O(1) zero-gap attainment in multi-slot full-suffix jump-peel whenever the first slot D₀ contains a coprime pair with sufficient multiplicities. When no pair of block sizes in D₀ is coprime, however, every pairwise reduction collapses. We resolve this three-generator frontier for the canonical pairwise-scaled family (a, b, c) = (pq, pr, qr) with pairwise coprime integers p, q, r ≥ 2, whose global gcd is 1 while every pairwise gcd is strictly greater than 1. Let G = 2pqr − pq − pr − qr + 1 be the classical unbounded conductor, D₀ = [a]^(n_(a)) ⊔ [b]^(n_(b)) ⊔ [c]^(n_(c)), and C₀ = n_(a)a + n_(b)b + n_(c)c. We prove that if n_(a) ≥ r − 1, n_(b) ≥ q − 1, n_(c) ≥ p − 1, and C₀ ≥ 2G, then every integer x ∈ {G, G + 1, …, C₀ − G} lies in the bounded subset-sum set 𝒮₀, with an explicit O(1) constructive witness obtained by Chinese Remainder Theorem (CRT) lifting and greedy quotient packing. Complementation symmetry x ↦ C₀ − x makes the upper-bound proof identical to the lower-bound proof. As an immediate corollary, multi-slot full-suffix jump-peel attains zero gap in O(1) time whenever the residual demand d₀^(req) = m_(r) − A falls in [G, C₀ − G]. Finally, we prove exact sharpness: G − 1 ∉ 𝒮₀ always, and lowering n_(a) to r − 2 creates unrepresentable canonical holes inside [G, C₀ − G] (witnessed on (6, 10, 15), (6, 14, 21), (10, 14, 35), and (12, 15, 20)). A pure-integer dual-mode verifier checks all 21 theorem, corollary, and sharpness assertions across 79 interior window integers with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-multiplicity-three-generator-frobenius-windows-reproduction-1.0.0.zip | 155,845 | `0ca2c660cae57dc6efe922f5e25906c8345d8b2d8131c507fb5fe45a92cbe10b` | [Zenodo](https://zenodo.org/records/25624642/files/bounded-multiplicity-three-generator-frobenius-windows-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_bounded-multiplicity-three-generator-frobenius-windows.pdf](Jung_2026_bounded-multiplicity-three-generator-frobenius-windows.pdf) | 149,284 | `8b93aca81758421dcc448dac420b5819e2373c70961ce4376698c5912c53a8c8` | [Zenodo](https://zenodo.org/records/25624642/files/Jung_2026_bounded-multiplicity-three-generator-frobenius-windows.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq30.py` (-ISB, -ISBO): `SUMMARY PASSED=21 FAILED=0 FROB_TRIPLES=9 WIN_INTS=79 JP_ZERO_GAP=6 SHARP_HOLES=6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624642](https://doi.org/10.5281/zenodo.25624642) |

## Cite

```bibtex
@misc{jung25624641,
  author = {Jung, Henry Chan},
  title = {Bounded-Multiplicity Three-Generator Frobenius Windows for Pairwise-Scaled Triples and O(1) Zero-Gap Attainment},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25624642}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
