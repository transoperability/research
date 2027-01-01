# The Hexatriacontic Second Level Modulo 3(111): Q9(sigma)36 Support Jump (6/48 to 10/48), Direct Entry of Q81(sigma)35 (50/120), and Shift-27 Negation Breaking Modulo 9

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25612893](https://doi.org/10.5281/zenodo.25612893) · [All versions: 10.5281/zenodo.25543078](https://doi.org/10.5281/zenodo.25543078) · [Zenodo record](https://zenodo.org/records/25612893)

**Keywords:** 3-adic congruences, Bernoulli numbers, Catalan numbers, multiple harmonic sums, Frobenius collapse, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We certify, on the tested range 0 ≤ k ≤ 119, the second hexatriacontic level of a 3-adic Hensel–Catalan congruence tower at modulus M_(Y) = 3¹¹¹ (difference modulus M_(D) = 3¹⁰⁸ = M_(Y)/27). Prime-p multiple harmonic sums and Wolstenholme congruences are studied in; the specific quartic Hensel branch and block-lifting engine certified here are defined explicitly in Section 1. We verify four finite exact results on 0 ≤ k ≤ 119: (1) the bare hexatriacontic layer Q₉(σ)³⁶ (mod 9) has 10/48 nonzero entries on [72,119] (compared with the prior-level baseline 6/48), adding four v₃ = 1 entries {(75, 6), (87, 6), (102, 3), (114, 3)}, all divisible by 3 (mod-3 split (10, 0, 0)), with shift-27 negation a_(k + 27) ≡ −a_(k) (mod 9) holding on four pairs and breaking at 90 → 117 (2 → 1) while doubling modulo 3 survives; (2) compared directly against the exact Hensel difference d_(k) = ((y_(k) − γ_(k)) mod M_(Y))/27 using the signed Catalan expansion d = ∑_m=1^36 c_m Q^m γ^1-2m, truncation mismatch counts modulo 3¹⁰⁸ are 50/120 at m_(max) = 34 (direct entry of Q₈₁(σ)³⁵), 48/120 at m_(max) = 35 (range [72,119], split (16, 16, 16)), and 0/120 at m_(max) = 36; (3) the boundary terms satisfy T₁₁₁ = 2 ⋅ 3¹¹⁰, q₁₁₁ = 1 ⋅ 3¹⁰⁷, and T₁₁₂ = q₁₁₂ = 0 (automatic from 3^(k − 1) for k ≥ 112); and (4) the carried-over block-lifting engine B₂₃ = 3²³ = 94143178827 stays defect-free at 3¹¹¹ (v₃(d₂₃) = 114, leading digit 2 (mod 3)). A standalone pure-Python verifier passes 83/83 exact checks in dual mode with zero-byte diff, including 27-divisibility for all 0 ≤ k < 120, direct d_(k) comparison, three negative-control mutants (exit 1), and strict CLI rejection (exit 2).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_hexatriacontic-second-level-modulo-3-111.pdf |  | `d79f9b7993f80710d5dcb39f99796c043cabfcc23c3f7954d54b880d33664de7` | [Zenodo](https://zenodo.org/records/25612893/files/Jung_2026_hexatriacontic-second-level-modulo-3-111.pdf?download=1) |
| hexatriacontic-second-level-modulo-3-111-reproduction-1.0.1.zip |  | `1f520c7198d7c7f568c1899424d6a4edf268b62fe1aa8554623934851c10f794` | [Zenodo](https://zenodo.org/records/25612893/files/hexatriacontic-second-level-modulo-3-111-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod91297581665113611259115979754590511595360241199911147_hexatriacontic.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25612893](https://doi.org/10.5281/zenodo.25612893) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25543079](https://doi.org/10.5281/zenodo.25543079) |

## Cite

```bibtex
@misc{jung25543078,
  author = {Jung, Henry Chan},
  title = {The Hexatriacontic Second Level Modulo 3(111): Q9(sigma)36 Support Jump (6/48 to 10/48), Direct Entry of Q81(sigma)35 (50/120), and Shift-27 Negation Breaking Modulo 9},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25612893}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
