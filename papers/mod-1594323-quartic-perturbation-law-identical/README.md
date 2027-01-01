# Mod-1594323 Quartic Perturbation Law, Identical Excess-5 Quartic Cancellation, and the Seven-Level Excess-5 Valuation Cascade

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25603458](https://doi.org/10.5281/zenodo.25603458) · [All versions: 10.5281/zenodo.25413235](https://doi.org/10.5281/zenodo.25413235) · [Zenodo record](https://zenodo.org/records/25603458)

**Keywords:** Luce mixtures, Laurent tower, 3-adic valuation, Hensel lifting, Granville-Lucas theorem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We cross the quartic barrier of the odd-cycle Luce-mixture Laurent tower series y(σ) = ∑_(k ≥ 0)y_(k)σ^(k) by lifting from modulus 3¹² = 531441 to modulus 3¹³ = 1594323. Exact rational Hensel extraction through k = 16 reveals that S₁₁ and S₁₂ both activate simultaneously (T₁₁ ≡ T₁₂ ≡ 531441 (mod 1594323), v₃ = 12), while T₁₃, …, T₁₆ vanish modulo 1594323 (v₃ = 13, 13, 14, 16). Simultaneously, the first quartic perturbation term +2 ⋅ 531441 Q₃(σ)⁴γ(σ)⁻⁷ activates for the first time in the tower: omitting it produces 35/120 mismatches against direct Hensel extraction (first at k = 8), whereas including it yields 0/120 mismatches. We then prove unconditionally that this quartic term cancels identically modulo 3 on the entire excess-5 progression m ≡ 2 (mod 3) (k = 9r + 7, all r ≥ 0) via Frobenius reduction (1 + 2σ)⁻³ ≡ (1 + 2σ³)⁻¹ and Lucas triple-block cancellation. Fast Granville–Lucas evaluation shows that all 18 tested d₃ = 1 blocks q^(′) = 81t + 46 (0 ≤ t < 18, up to k = 3112468) vanish to v₃ ≥ 13, while on d₃ = 2 the sub-branches q^(′) = 243t + 154 and q^(′) = 243t + 235 lock at v₃ = 12 for the tested range 0 ≤ t < 6 exactly when t ≡ 0 (mod 3); more precisely y_(3m + 1) ≡ 2 ⋅ 531441 b_(⌊t/3⌋) (resp. 531441 b_(⌊t/3⌋)) for t ≡ 0 (mod 3) and ≡ 0 otherwise, where b_(n) ∈ {0, 1, 2} is the mod-3 Lucas character, so the lock requires b_(⌊t/3⌋) ≠ 0 (e.g. t = 6 and t = 18 do not lock), resolving v₃(y₃₃₇₁₆₅) = v₃(y₅₁₄₃₁₂) = 12.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mod-1594323-quartic-perturbation-law-identical-reproduction-1.0.3.zip |  | `0d0f601655591f6e5e658c45d14866dac17f10a640989fbd82c949da3b01db49` | [Zenodo](https://zenodo.org/records/25603458/files/mod-1594323-quartic-perturbation-law-identical-reproduction-1.0.3.zip?download=1) |
| Jung_2026_mod-1594323-quartic-perturbation-law-identical.pdf |  | `c21c1534349ef7f2e30b50d6248cfa3a798f0291ef612510bbee913ce2eb1601` | [Zenodo](https://zenodo.org/records/25603458/files/Jung_2026_mod-1594323-quartic-perturbation-law-identical.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod1594323_quartic.py` (-ISB, -ISBO): `TOTAL: 56/56 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25603458](https://doi.org/10.5281/zenodo.25603458) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552897](https://doi.org/10.5281/zenodo.25552897) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25500399](https://doi.org/10.5281/zenodo.25500399) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25413236](https://doi.org/10.5281/zenodo.25413236) |

## Cite

```bibtex
@misc{jung25413235,
  author = {Jung, Henry Chan},
  title = {Mod-1594323 Quartic Perturbation Law, Identical Excess-5 Quartic Cancellation, and the Seven-Level Excess-5 Valuation Cascade},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25603458}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
