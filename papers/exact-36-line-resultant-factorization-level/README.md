# Exact 36-Line Resultant Factorization, Level-2 Bridge Obstruction, and Infinite Witness Families in Six-Body Triangle Pairs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-17 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25312508](https://doi.org/10.5281/zenodo.25312508) · [All versions: 10.5281/zenodo.25288603](https://doi.org/10.5281/zenodo.25288603) · [Zenodo record](https://zenodo.org/records/25312508)

**Keywords:** central configurations, singular sequences, Sylvester resultant, planar six-body problem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on the rigid-translation gauge reduction for all-level-3 planar six-body triangle pairs (Concept DOI 10.5281/zenodo.24737570), we establish three global structural results on the gauge-reduced (δ̃₁, δ̃₂)-plane, where δ̃₁ = δ₁ − δ₃ and δ̃₂ = δ₂ − δ₃. First, on the collapse hyperplane δ̃₂ = 1, the 12 × 12 Sylvester resultant factors exactly as R(m₁, m₂; δ̃₁, 1) = (m_(1, B)m_(1, C))³⁶G(−δ̃₁)⁶, and the Diagram 5 collapse point (2, 4, 3) yields F_(2, 4, 3)(t) = 140⁶(t − 1)⁶ with deg gcd (F_(2, 4, 3), G₅) = 2. Second, we prove a level-2 bridge obstruction: whenever |δ̃₁| → ∞ with δ̃₂ bounded, all six roots of F_(δ̃₁, δ̃₂) escape as −δ̃₁ + O(1) and R(m₁, m₂; δ̃₁, δ̃₂) ∼ (m_(1, B)m_(1, C)m_(2, B)m_(2, C))³⁶δ̃₁³⁶ ≠ 0. Third, we construct two infinite integer witness lines: δ̃₁ = 48 − 49δ̃₂ at t₀ = 1 for Diagram 5 (recovering the isolated point (100, 2, 3) at δ̃₂ = −1) and δ̃₁ = 51 − 49δ̃₂ at t₀ = −2 for the Diagram 79 mass permutation m₂^(σ) = (4, 4, 1). Exact Bareiss integer determinants and division-free Sylvester annihilations certify all claims with zero floating-point operations.
Open question. Section 4 lists five open questions: (1) Multi-scale bridge coupling - how does the 36-line resultant factorization and witness-line geometry generalize when the relative triangle scale $\lambda \in \mathbb{Z}\setminus\{0\}$ is relaxed beyond $\lambda = 1$? (2) Complete $S_3$ mass-permutation classification - for Diagram 79 and Diagram 80, which remaining $S_3$ mass permutations admit rational roots $t_0 \in \mathbb{Q}$ and infinite integer witness lines at $\lambda = 1$ or under parity-unlocked even scales? (3) Asymptotic window for non-equal masses - can the level-2 obstruction asymptotics of Theorem 2(c) be supplemented by an exact degree-36 finite-difference certificate for Diagram 5 masses, where the asymptotic ratio converges only at $|\tilde\delta_1| \sim 10^5$-$10^6$? (4) Higher-order collapse loci - do other algebraic curves in the $(\tilde\delta_1, \tilde\delta_2)$-plane besides $\tilde\delta_2 = 1$ yield complete power factorizations of the $12\times 12$ Sylvester resultant? (5) Formal proof mechanization - can the exact 36-line Bareiss determinant factorization and witness-line annihilations be formally verified in Lean 4? First challenge: lambda = 2 (even scale) on Diagram 79/80: rational root t0 in Q outside the lambda = 1 witness lines Start from: evidence/verify.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_exact-36-line-resultant-factorization-level.pdf](Jung_2026_exact-36-line-resultant-factorization-level.pdf) | 85,406 | `md5:feb86b2c738947c9fd9a6f06f4a62239` | [Zenodo](https://zenodo.org/records/25312508/files/Jung_2026_exact-36-line-resultant-factorization-level.pdf?download=1) |
| exact-36-line-resultant-factorization-level-reproduction-1.0.1.zip | 94,322 | `md5:d7640a08daed901beca8f1229915c8f1` | [Zenodo](https://zenodo.org/records/25312508/files/exact-36-line-resultant-factorization-level-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-17 | [10.5281/zenodo.25312508](https://doi.org/10.5281/zenodo.25312508) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25288604](https://doi.org/10.5281/zenodo.25288604) |

## Cite

```bibtex
@misc{jung25288603,
  author = {Jung, Henry Chan},
  title = {Exact 36-Line Resultant Factorization, Level-2 Bridge Obstruction, and Infinite Witness Families in Six-Body Triangle Pairs},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25312508}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
