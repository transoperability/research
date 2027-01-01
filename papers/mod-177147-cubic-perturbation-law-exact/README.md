# Mod-177147 Cubic Perturbation Law, Exact Valuation v3(y41920) = 10, and the Five-Level Excess-5 Valuation Cascade

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25631516](https://doi.org/10.5281/zenodo.25631516) · [All versions: 10.5281/zenodo.25409616](https://doi.org/10.5281/zenodo.25409616) · [Zenodo record](https://zenodo.org/records/25631516)

**Keywords:** Luce mixtures, Laurent tower, 3-adic valuation, Hensel lifting, Granville-Lucas theorem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact 3-adic perturbation law of the odd-cycle Luce-mixture Laurent tower series y(σ) = ∑_(k ≥ 0)y_(k)σ^(k) from modulus 3¹⁰ = 59049 to modulus 3¹¹ = 177147. Exact rational Hensel extraction through k = 13 shows that S₁₀ = −1314268071/256 turns nonzero (T₁₀ ≡ 118098 (mod 177147), v₃(T₁₀) = 10), while T₁₁, T₁₂, T₁₃ vanish modulo 177147. Because 3¹² ≡ 0 (mod 3¹¹), no quartic correction enters: the exact same cubic structure y(σ) ≡ γ(σ) + 27 d(σ) (mod 177147) holds with Q₆₅₆₁, Q₂₄₃² mod 243, and Q₉³ mod 9 (0 mismatches against direct Hensel extraction across 0 ≤ k < 120). Using fast Granville–Lucas unit-factorial evaluation across 18 triply-vanishing excess-5 blocks q^(′) = 27s + 19 (0 ≤ s < 18, m = 729q^(′) + 122, k = 3m + 1, reaching k = 1045753), we observe a fourth-digit splitting law (verified for 0 ≤ s < 18): y_(3m + 1) ≡ 2 ⋅ 59049 b_(⌊s/3⌋) 1_(s ≡ 0 (mod 3)) (mod 177147). In particular, at the smallest triply-vanishing block (q^(′) = 19, m = 13973, k = 41920), we prove y₄₁₉₂₀ ≡ 118098 (mod 177147) and hence the exact valuation v₃(y₄₁₉₂₀) = 10, while the smallest quadruply-vanishing (v₃ ≥ 11) excess-5 block occurs at q^(′) = 46, m = 33656, k = 100969 (certified by checking all 0 ≤ q^(′) < 46).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_mod-177147-cubic-perturbation-law-exact.pdf](Jung_2026_mod-177147-cubic-perturbation-law-exact.pdf) | 139,933 | `da6a9e5dfe51fcd8e03850f2f7838bc77405a2d78196151a36ff3e4832b28e2d` | [Zenodo](https://zenodo.org/records/25631516/files/Jung_2026_mod-177147-cubic-perturbation-law-exact.pdf?download=1) |
| mod-177147-cubic-perturbation-law-exact-reproduction-1.0.4.zip | 166,788 | `bc11fce3ef932c9892b0a5ae8876769551410b56584cdf753dd0f5bc9b03287e` | [Zenodo](https://zenodo.org/records/25631516/files/mod-177147-cubic-perturbation-law-exact-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod177147_exc5.py` (-ISB, -ISBO): `NEGATIVE_CONTROL_WRONG_D3_RULE_MISMATCHES_18: 4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25631516](https://doi.org/10.5281/zenodo.25631516) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25603522](https://doi.org/10.5281/zenodo.25603522) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552926](https://doi.org/10.5281/zenodo.25552926) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25500447](https://doi.org/10.5281/zenodo.25500447) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25409617](https://doi.org/10.5281/zenodo.25409617) |

## Cite

```bibtex
@misc{jung25409616,
  author = {Jung, Henry Chan},
  title = {Mod-177147 Cubic Perturbation Law, Exact Valuation v3(y41920) = 10, and the Five-Level Excess-5 Valuation Cascade},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25631516}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
