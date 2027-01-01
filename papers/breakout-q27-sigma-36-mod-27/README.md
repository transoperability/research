# Breakout of Q27(sigma)^36 mod 27, Exposure of Q81(sigma)^36 mod 81, and Debut of Q3(sigma)^37 Modulo 3^112

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25618305](https://doi.org/10.5281/zenodo.25618305) · [All versions: 10.5281/zenodo.25540912](https://doi.org/10.5281/zenodo.25540912) · [Zenodo record](https://zenodo.org/records/25618305)

**Keywords:** 3-adic, Catalan, Hensel, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Advancing the 3-adic Hensel–Catalan–Frobenius tower to M_(Y) = 3¹¹² (54 digits; difference modulus M_(D) = 3¹⁰⁹) on the finite range 0 ≤ k ≤ 119, and correcting the v1.0.0 Catalan coefficient to the exact signed binomial expansion c_(m) = (−1)^(m − 1)C_(m − 1) 3^(3m − 3)/2^(m − 1), we establish both the modulo-27 breakout of Q₂₇(σ)³⁶ (35/48) and the full modulo-81 exposure of Q₈₁(σ)³⁶ (v₃(c₃₆) = 105, u₈₁ = 16). Lifting modulo 27 breaks the modulo-3 confinement (k ≡ 0 (mod 3)) to 35/48 via 25 new v₃ = 2 entries (split (15, 10, 10), 13 zero gaps), with exact shift-27 negation holding on 12/17 pairs, four v₃ = 2 carries ≡ 9 (mod 27), one mod-9 break at (90,117), and 17/17 mod-3 doubling. At M_(D) = 3¹⁰⁹, the true residual precision is 3¹⁰⁹ ⁻ ¹⁰⁵ = 81: Q₈₁(σ)³⁶ mod 81 reaches 42/48 support (split (15, 14, 13), v₃ counts {0: 6, 1: 4, 2: 25, 3: 7}, leaving 6 gaps {74, 93, 97,101,115,119}), while c₃₇ is alive (v₃(c₃₇) = 108, unit 1), exposing Q₃(σ)³⁷ (16/46 entries) and c₃₈ ≡ 0 (mod 3¹⁰⁹). Truncation mismatches modulo 3¹⁰⁹ are 50/120 at m_(max) = 34, 46/120 at m_(max) = 35, 16/120 at m_(max) = 36 (all v₃ = 108), and 0/120 at m_(max) = 37. Boundary terms satisfy T₁₁₂ ≡ 2 ⋅ 3¹¹¹ (mod M_(Y)) and q₁₁₂ ≡ 3¹⁰⁸ (mod M_(D)) (T₁₁₃ ≡ q₁₁₃ ≡ 0 forced by the 3^(k − 1) factor). The carried-over block-lifting engine B₂₃ = 3²³ stays defect-free (v₃(d₂₃) = 114, leading digit 2 (mod 3)). A standalone read-only pure-stdlib verifier passes 84/84 exact checks identically in normal and optimized modes, with strict CLI validation rejecting unknown or out-of-range --mutate arguments (exit 2).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_breakout-q27-sigma-36-mod-27.pdf |  | `0416d74be18a72919b1b931786a90428e42c4c27e6d21d4b6bdf0dd62dd3fb5a` | [Zenodo](https://zenodo.org/records/25618305/files/Jung_2026_breakout-q27-sigma-36-mod-27.pdf?download=1) |
| breakout-q27-sigma-36-mod-27-reproduction-1.0.1.zip |  | `295962b31cb4790b8a4ac24f5d3460df3d5604cd42408c75abd9fdaa99d944d9` | [Zenodo](https://zenodo.org/records/25618305/files/breakout-q27-sigma-36-mod-27-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod273892744995340833777347939263771534786080723599733441_hexatriacontic.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25618305](https://doi.org/10.5281/zenodo.25618305) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25540913](https://doi.org/10.5281/zenodo.25540913) |

## Cite

```bibtex
@misc{jung25540912,
  author = {Jung, Henry Chan},
  title = {Breakout of Q27(sigma)^36 mod 27, Exposure of Q81(sigma)^36 mod 81, and Debut of Q3(sigma)^37 Modulo 3^112},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618305}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
