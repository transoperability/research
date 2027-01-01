# Dimensions of the varieties of algebras with a multiplicative or quasi-multiplicative basis

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25669574](https://doi.org/10.5281/zenodo.25669574) · [All versions: 10.5281/zenodo.25637223](https://doi.org/10.5281/zenodo.25637223) · [Zenodo record](https://zenodo.org/records/25669574)

**Keywords:** multiplicative basis, quasi-multiplicative basis, varieties of algebras, degenerations, Zariski closure, Lie algebras, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact dimensions of the Zariski closures of the varieties of n-dimensional complex algebras admitting a multiplicative basis in all three standard classes—general, commutative, and anticommutative—giving an independent proof of Conjecture 3 of Kaygorodov, Khudoyberdiyev, and Yusupov for every n (first proved in, 24 December 2026): M_n = 2n^2 - n and M_n^com = (3n^2 - n)/2 for all n ≥ 2, and M_n^anti = 3n(n-1)/2 for all n ≥ 3, and none of the three sets is closed. The proof combines the known upper bounds (Proposition 37 of) with the cyclic multiplication type k(i, j) = i + j mod n and elementary exact witnesses: the group algebra ℂ[ℤ/n] for the general and commutative cases, and λ_(ij) = j − i for the anticommutative case. We also determine the exact dimension of the quasi-multiplicative locus Q_n in all three classes: (n − 1)³ + 5(n − 1) (general, n ≥ 2), (n − 1)(n² − n + 8)/2 (commutative, n ≥ 2), and (n − 1)(n² − 3n + 8)/2 (anticommutative, n ≥ 4). In addition, we exhibit a single algebra A_(n)^(ε) with a multiplicative basis that degenerates to L_(n)^(ε) for every n ≥ 3 (ε ∈ {−1, +1}), extending the disproof of Conjecture 9 of (first established for anticommutative algebras and closures by P. Bijwe on 24 December 2026) to single-orbit degenerations for n ≥ 4 and to commutative algebras, and we show that no Lie algebra other than L_(n) itself degenerates to L_(n). For completeness we include a self-contained proof that L_(n)^(ε) has no quasi-multiplicative basis for n ≥ 3; the anticommutative case ε = −1 and the resulting formula N_(q)(n) = n + 1 are due to P. Bijwe (24 December 2026). Accompanying verification scripts check exact ranks modulo 2³¹ − 1 and symbolic degenerations, and a Lean 4 file formalises the linear systems over the integers: over the integers, the linear systems have only the zero solution for all n and all shifts, plus dimension identities; closures, degenerations, and Theorems B to E are not formalised.

Open question. For n = 2, how many irreducible components of dimension 6 does M_2 have? The number lies between 1 and 9 (since 9 of the 10 multiplication types up to relabelling have full rank 6).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mult-basis-dimensions-reproduction-1.0.2.zip |  | `d11cbf6d11f3df9276a6244720c1a2656dfab17cbb50dc3d0a0dd750785d793a` | [Zenodo](https://zenodo.org/records/25669574/files/mult-basis-dimensions-reproduction-1.0.2.zip?download=1) |
| Jung_2026_mult-basis-dimensions.pdf |  | `d0416cad2cf21f931881f65b466d1644956aea89f7e8b26d7b80cc6ae164c4ef` | [Zenodo](https://zenodo.org/records/25669574/files/Jung_2026_mult-basis-dimensions.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `MultBasis.lean`, `README.md`, `SHA256SUMS`, `independent_check.py`, `main.tex`, `verify_mb.c`, `verify_mb.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MultBasis.lean`: `'MultBasis.group_algebra_shift_kernel_vanishes' depends on axioms: [propext, Quot.sound]`
- `verify_mb.c` (-O0, -O3): `stream_hash=970f6611d004b5a5`
- `independent_check.py` (-ISB, -ISBO): `RESULT ALL PASS`
- `verify_mb.py` (-ISB, -ISBO): `stream_hash=970f6611d004b5a5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25669574](https://doi.org/10.5281/zenodo.25669574) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25641231](https://doi.org/10.5281/zenodo.25641231) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25637224](https://doi.org/10.5281/zenodo.25637224) |

## Cite

```bibtex
@misc{jung25637223,
  author = {Jung, Henry Chan},
  title = {Dimensions of the varieties of algebras with a multiplicative or quasi-multiplicative basis},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25669574}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
