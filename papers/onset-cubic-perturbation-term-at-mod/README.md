# Onset of the Cubic Perturbation Term at Mod 59049, Identical Excess-5 Cubic Cancellation, and Uniform v3 >= 10 Jump

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25409648](https://doi.org/10.5281/zenodo.25409648) · [All versions: 10.5281/zenodo.25409647](https://doi.org/10.5281/zenodo.25409647) · [Zenodo record](https://zenodo.org/records/25409648)

**Keywords:** Luce mixtures, Laurent tower, 3-adic valuation, Hensel lifting, Frobenius endomorphism, Granville-Lucas theorem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact 3-adic analysis of the odd-cycle Luce-mixture Laurent tower series y(σ) = ∑_(k ≥ 0)y_(k)σ^(k) from modulus 3⁹ = 19683 to modulus 3¹⁰ = 59049, where two qualitatively new phenomena appear simultaneously: the quartic coefficient S₉ = 194244099/256 turns nonzero (T₉ ≡ 19683 (mod 59049)), and the cubic perturbation term +19683 ⋅ 2⁻¹Q₃(σ)³γ(σ)⁻⁵ (mod 59049) becomes active for the first time. We verify this cubic law against direct mod-59049 Hensel extraction across 0 ≤ k < 120 (0 mismatches with the cubic term; 60 mismatches without it, starting at k = 6). Next, combining the Frobenius identity Q₃(σ)³ ≡ σ⁶ + 2σ⁹ + 2σ¹² (mod 3) with an O(log₃k) triple-cancellation identity for ∑_q=0^m b_q 3, we prove unconditionally that the cubic term vanishes identically along the entire excess-5 progression m = 729q^(′) + 122, k = 3m + 1. Finally, fast Granville–Lucas evaluation across all 12 triply-vanishing blocks q^(′) = 27s + 19 (0 ≤ s < 12, up to k = 691459) reveals a uniform full-level jump: y_(3m + 1) ≡ 0 (mod 59049) (v₃ ≥ 10) on every tested block.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| onset-cubic-perturbation-term-at-mod-reproduction-1.0.0.zip |  | `8e617b7f82d18efa1f18a5a5d0a44f81f0b2e16b410c7e4d6e74d0d932af0b30` | [Zenodo](https://zenodo.org/records/25409648/files/onset-cubic-perturbation-term-at-mod-reproduction-1.0.0.zip?download=1) |
| Jung_2026_onset-cubic-perturbation-term-at-mod.pdf |  | `580b61cadb228a0cab466ff3cbe4cefb414c91c6b3345cebe02cac87c8505362` | [Zenodo](https://zenodo.org/records/25409648/files/Jung_2026_onset-cubic-perturbation-term-at-mod.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod59049_cubic.py` (-ISB, -ISBO): `SAMPLES_12: [(19, 41920, 0, 0), (46, 100969, 0, 0), (73, 160018, 0, 0), (100, 219067, 0, 0), (127, 278116, 0, 0), (154, `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25409648](https://doi.org/10.5281/zenodo.25409648) |

## Cite

```bibtex
@misc{jung25409647,
  author = {Jung, Henry Chan},
  title = {Onset of the Cubic Perturbation Term at Mod 59049, Identical Excess-5 Cubic Cancellation, and Uniform v3 >= 10 Jump},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25409648}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
