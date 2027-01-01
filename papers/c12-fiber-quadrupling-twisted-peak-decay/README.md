# Exhaustive Integer Certification of C12 3D Morse Perfection on Four Mapping Tori at wz,base=10^4

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25778969](https://doi.org/10.5281/zenodo.25778969) · [All versions: 10.5281/zenodo.25460443](https://doi.org/10.5281/zenodo.25460443) · [Zenodo record](https://zenodo.org/records/25778969)

**Keywords:** discrete Morse theory, mapping torus, graph Laplacian, exact integer verification, Davis-Kahan theorem, B2AGI, Transoperability, Theory of Transoperability, ToT, Davis--Kahan theorem

## Abstract

Prior release v1.0.1 reported 34 exact witnesses for 3D cubical lower-star Morse perfection (c₀, c₁, c₂, c₃) = (1, 3, 3, 1) on C₁₂ orientable mapping tori T_(m, k)×_(ϕ)C₁₂ (776 nonconstant modes per seam across (m, k) ∈ {(4, 3), (5, 3), (5, 4), (6, 3)}) at fixed vertical coupling w_(z, base) = 10⁴. However, v1.0.1 used a non-scale-invariant Davis–Kahan inequality carrying a spurious ∥v_(int)∥₂² factor and lacked exclusion certificates for the remaining nonconstant modes. Here we replace that check with a homogeneous, scale-invariant spectral-theorem certificate (T = 10²⁴) covering all 12 integer Laplacians and all 2,328 nonconstant modes (, pure standard library, zero floats). Every eigenvalue is strictly isolated by its spectral interval [c − R, c + R], and every nonconstant mode satisfies 8∥r∥₂² < (Gd)² with worst ordering ratio at most 241,430/1,000,000. Exhaustive classification certifies that out of 776 nonconstant modes per seam, exactly 11 (id, profile [3, 3, 2, 3]), 11 (s_(⌊m/2⌋), profile [4, 1, 1, 5]), and 12 (σ, profile [3, 3, 3, 3]) satisfy (1, 3, 3, 1) for both signs, while the other 2,294 modes fail. Independent cellular boundary elimination confirms rank_(ℚ)(∂₃) = rank_(𝔽₂)(∂₃) = 143 (β₃ = 1) for all three orientable seams on (4, 3) × C₁₂ and parity mismatch (144,143) for non-orientable τ. Because the C₉ comparison counts (11, 13, 14) lack exhaustive exclusion certificates in this archive, claims of decay from C₉, coupling optimality, and asymptotic O(1) ceilings are explicitly reserved pending C₉ certification.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_c12-fiber-quadrupling-twisted-peak-decay.pdf |  | `b75bba7fa290729e91d6695bc20853e2a0a6f49043b05bae5b9adc43537ee895` | [Zenodo](https://zenodo.org/records/25778969/files/Jung_2026_c12-fiber-quadrupling-twisted-peak-decay.pdf?download=1) |
| c12-fiber-quadrupling-twisted-peak-decay-reproduction-1.0.3.zip |  | `f1624cdcbe79a0bfc22d538ba7e9736fa24f0c75290d4133f02b7397c35c022e` | [Zenodo](https://zenodo.org/records/25778969/files/c12-fiber-quadrupling-twisted-peak-decay-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-fiber-lengthening-1.0.1.tex`, `c12_fiber_3d_witnesses.json`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `controls.py` (-ISB, -ISBO): `sign and scale preserved`
- `verify.py` (-ISB, -ISBO): `PASS {'untwisted': [11, 776], 'half_twist': [11, 776], 'point_inv': [12, 776]}`
- `check_topology_ranks.py` (-ISB, -ISBO): `TOPOLOGY_CONTROLS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25778969](https://doi.org/10.5281/zenodo.25778969) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25488499](https://doi.org/10.5281/zenodo.25488499) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25460444](https://doi.org/10.5281/zenodo.25460444) |

## Cite

```bibtex
@misc{jung25460443,
  author = {Jung, Henry Chan},
  title = {Exhaustive Integer Certification of C12 3D Morse Perfection on Four Mapping Tori at wz,base=10^4},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25778969}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
