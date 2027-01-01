# Confluent Vandermonde Obstructions, Arbitrary-Multiplicity Hermite Kernels, and Zero-Divisor Challenge Collapse over Composite Rings

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-16 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25289082](https://doi.org/10.5281/zenodo.25289082) · [All versions: 10.5281/zenodo.25289081](https://doi.org/10.5281/zenodo.25289081) · [Zenodo record](https://zenodo.org/records/25289082)

**Keywords:** Confluent Vandermonde, Hermite interpolation, Hasse derivatives, Zero divisors, Composite rings, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier analyses of polynomial quotient checks over finite commutative rings R = ℤ/nℤ resolved the zero-divisor false-positive kernel only for s = 2 simple evaluation points (m₁ = m₂ = 1). We extend this theory in three directions: arbitrary point counts s ≥ 1, arbitrary Hasse-derivative multiplicities m₁, …, m_(s) ≥ 1 (M = ∑_r=1^s m_r), and batched challenges γ ∈ ℤ/nℤ. First, we prove that the M × M Hasse-Hermite evaluation matrix H_(S) has exact confluent Vandermonde determinant det H_(S) = ∏_(1 ≤ ℓ < r ≤ s)(z_(r) − z_(ℓ))^(m_(ℓ)m_(r)), so ker Φ_(S) = {0} over ℤ/nℤ if and only if all pairwise differences z_(r) − z_(ℓ) are units modulo n, while | _S| = _i=1^t | _S, p_i^e_i| factorizes by the Chinese Remainder Theorem. Second, for s = 2 with v_(p)(z₂ − z₁) = ν ≥ 1 over ℤ/p^(e)ℤ, Smith Normal Form invariant factors show that |ker Φ_(S)| can strictly exceed gcd (det H_(S), n) (e.g., 27 > 9 at (m₁, m₂) = (2, 2) over ℤ/9ℤ). Third, even when all evaluation points are pairwise coprime modulo n, batching L ≥ 2 polynomials over composite ℤ/nℤ breaks the L − 1 field bound: a zero-divisor shift in (n/p)R[X] produces n/p false-accepting challenges γ ≡ 1 (mod p) (at ℤ/15ℤ, 5/15 all residues and 4/8 units). A pure-integer verifier replays all confluent determinants, kernel counts, and batched ring collapses.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| confluent-vandermonde-obstructions-arbitrary-multiplicity-hermite-reproduction-1.0.0.zip | 134,555 | `5aef76a2e40c490395c447a73741e2a889546f0ecb6a23d118e91f8764f00bde` | [Zenodo](https://zenodo.org/records/25289082/files/confluent-vandermonde-obstructions-arbitrary-multiplicity-hermite-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_confluent-vandermonde-obstructions-arbitrary-multiplicity-hermite.pdf](Jung_2026_confluent-vandermonde-obstructions-arbitrary-multiplicity-hermite.pdf) | 127,702 | `cd63c3bc30b5640415b49b174906ee4c349919e5099300a968b26d4ee21a7ea8` | [Zenodo](https://zenodo.org/records/25289082/files/Jung_2026_confluent-vandermonde-obstructions-arbitrary-multiplicity-hermite.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CONFLUENT_RING_HERMITE_PASS vandermonde_cases=6 kernel_crt_cases=9 z15_bad_all=5/15 z15_bad_units=4/8 positive_controls=`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25289082](https://doi.org/10.5281/zenodo.25289082) |

## Cite

```bibtex
@misc{jung25289081,
  author = {Jung, Henry Chan},
  title = {Confluent Vandermonde Obstructions, Arbitrary-Multiplicity Hermite Kernels, and Zero-Divisor Challenge Collapse over Composite Rings},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25289082}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
