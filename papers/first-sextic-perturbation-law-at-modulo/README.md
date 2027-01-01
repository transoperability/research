# The First Sextic Perturbation Law at Modulo 3^(20) and the Twin Repunit Escalation Tower Through m = 8

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25876203](https://doi.org/10.5281/zenodo.25876203) · [All versions: 10.5281/zenodo.25419841](https://doi.org/10.5281/zenodo.25419841) · [Zenodo record](https://zenodo.org/records/25876203)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, $3$-adic perturbation, sextic activation, twin repunit tower

## Abstract

We lift the 3-adic perturbation law of the odd-cycle Laurent tower studied in this series (motivated by Suleymanov’s finite Luce-mixture model) from the pure-quintic ceiling 3¹⁹ to 3²⁰ = 3,486,784,401, the smallest modulus at which the sextic binomial term (m = 6) survives. Exact Hensel extraction gives simultaneous activation of T₁₈ = 1 ⋅ 3¹⁹ and T₂₀ = 2 ⋅ 3¹⁹, while T₂₁, T₂₂, T₂₃ ≡ 0 (mod 3²⁰). Because C(1/2, 6)54⁶ = −7 ⋅ 3¹⁹/16, the sextic constant in d(σ) reduces to c₆ ≡ 2 ⋅ 3¹⁶ (mod 3¹⁷), paired with Q₃(σ)⁶ ≡ σ¹² + σ¹⁵ + 2σ¹⁸ + 2σ²¹ + σ²⁴ (mod 3); omitting the sextic term produces 54 mismatches on 0 ≤ k < 120 (first at k = 12). On the checked range 1 ≤ r ≤ 100, t₆(27r + 7) ≡ t₆(81r + 7) ≡ 0 (mod 3), while quintic cancellation modulo 243 breaks at 18 indices (27r + 7, first at r = 2) and 12 indices (81r + 7, first at r = 1). Using a block evaluator at B = 3¹⁰ (O(B) precomputation, then O(log₃n) per query; BS₁ ≡ 0 (mod 3²⁰)), we extend the twin repunit tower through m = 8, finding re-convergence at y_(k) ≡ 1 ⋅ 3¹⁹ (mod 3²⁰) for u₇ = 1,093 and vanishing modulo 3²⁰ for u₈ = 3,280. All 57/57 checks pass in a read-only, pure-stdlib Python verifier.

Open question. Does the twin repunit escalation law v₃(y_(k(u_(m)))) = m + 12 persist across m = 9 and m = 10 (exactness observable at moduli 3²² and 3²³, respectively), and what is the exact leading unit at m = 8 modulo 3²¹?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| first-sextic-perturbation-law-at-modulo-reproduction-1.0.1.zip | 187,926 | `cde622c721613b98d7efb446e3844ce9ebc6a3ba9f3d89bff945dd81af7686ce` | [Zenodo](https://zenodo.org/records/25876203/files/first-sextic-perturbation-law-at-modulo-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_first-sextic-perturbation-law-at-modulo.pdf](Jung_2026_first-sextic-perturbation-law-at-modulo.pdf) | 148,740 | `109e5cfe97913ace2ae9889d1adbc6dc10f0fe7b2891c7b5bccb6ab91a13a0a3` | [Zenodo](https://zenodo.org/records/25876203/files/Jung_2026_first-sextic-perturbation-law-at-modulo.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod3486784401_sextic.py` (-ISB, -ISBO): `ALL CHECKS PASSED: 57/57`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25876203](https://doi.org/10.5281/zenodo.25876203) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25419842](https://doi.org/10.5281/zenodo.25419842) |

## Cite

```bibtex
@misc{jung25419841,
  author = {Jung, Henry Chan},
  title = {The First Sextic Perturbation Law at Modulo 3^(20) and the Twin Repunit Escalation Tower Through m = 8},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876203}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
