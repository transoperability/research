# F7 and F7^* are not 7-entropic: diagonal-pair forcing on M(K4) and related finite obstructions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25618445](https://doi.org/10.5281/zenodo.25618445) · [All versions: 10.5281/zenodo.25547429](https://doi.org/10.5281/zenodo.25547429) · [Zenodo record](https://zenodo.org/records/25618445)

**Keywords:** entropic matroids, Fano plane, dual Fano, generalized associativity, double-Markov property, T8 matroid, non-Pappus, finite obstructions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A finite matroid M = (E, r) is q-entropic if there exists a random vector (X_(e))_(e ∈ E) over a q-element alphabet whose marginal Shannon entropies satisfy H(X_(A)) = r(A)log q for every A ⊆ E. Kalantari and Khazaei proved that every 5-entropic matroid is representable over 𝔽₅, with the next prime case q = 7 being open. We prove unconditionally that every 7-entropic representation of M(K₄) extended by a point e completing 3-point lines through two opposite (non-collinear) pairs of points satisfies e = ϕ(x + z) for a bijection ϕ: ℤ₇ → ℤ₇ (), and deduce unconditionally that neither the Fano plane F₇ nor its dual F₇^(*) is 7-entropic (). The Fano proof exploits the third opposite pair to force ϕ(x + z) = h(x + y, y + z), contradicting injectivity of ϕ as y varies over ℤ₇; the dual Fano proof applies the Csiszár–Körner double-Markov property to the three legs (a, s), (b, q), (c, p) of F₇^(*) to recover a conditional 7-entropic representation of F₇. We also record an explicit nonlinear counterexample showing that adding a point on an existing 3-point line of M(K₄) does not force 𝔽₇-linearity. For the non-Desargues matroid and T₈, we prove only that neither is 𝔽₇-representable; whether either is 7-entropic is not proved here. For the non-Pappus matroid, we record its incidence data, the U_(2, 6) contraction simplification, exact positive controls (343-row 𝔽₇ Pappus and 729-row 𝔽₃² non-Pappus), and a proof sketch/conjecture awaiting full nine-coordinate gluing and symbolic derivation. Separately, U_(2, 5) is 7-entropic, and we record an arithmetic reconciliation of tabulated order-7 species and mate counts. All finite arithmetic and positive-control checks are reproduced by a dependency-free exact-integer verifier; a companion Lean 4 file formalizes finite identities only.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| five-families-matroids-that-are-not-reproduction-1.0.3.zip |  | `3fc0fd1fb0c8f1bb70ebea4b8b22d6d16bdbe1974baa3e053046f7f8bb20ff1a` | [Zenodo](https://zenodo.org/records/25618445/files/five-families-matroids-that-are-not-reproduction-1.0.3.zip?download=1) |
| Jung_2026_five-families-matroids-that-are-not.pdf |  | `26718450170483a86198990c995864d8ff244b1232945ed560782e46fdaaa3d9` | [Zenodo](https://zenodo.org/records/25618445/files/Jung_2026_five-families-matroids-that-are-not.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_non7_entropic.log`, `verify_non7_entropic.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Non7EntropicIdentities.lean`: `'Non7EntropicIdentities.t8_char3_vs_char7' does not depend on any axioms`
- `verify_non7_entropic.py` (-ISB, -ISBO): `NON7_ENTROPIC_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25618445](https://doi.org/10.5281/zenodo.25618445) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25614958](https://doi.org/10.5281/zenodo.25614958) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25547430](https://doi.org/10.5281/zenodo.25547430) |

## Cite

```bibtex
@misc{jung25547429,
  author = {Jung, Henry Chan},
  title = {F7 and F7^* are not 7-entropic: diagonal-pair forcing on M(K4) and related finite obstructions},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618445}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
