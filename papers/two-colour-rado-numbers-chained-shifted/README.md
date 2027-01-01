# Two-Colour Rado Numbers for a Chained Shifted Schur System

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25674314](https://doi.org/10.5281/zenodo.25674314) · [All versions: 10.5281/zenodo.25618492](https://doi.org/10.5281/zenodo.25618492) · [Zenodo record](https://zenodo.org/records/25674314)

**Keywords:** Rado numbers, shifted Schur equations, Ramsey theory, colouring certificates, formal verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers c, k ∈ ℤ, consider the chained shifted Schur system S₃(c, k): x₁ + x₂ + c = z, z + y₁ + k = y₀ over the positive integers, where variables may repeat. Following Bakshi, Chandran, and Nanoti (arXiv:2612.38934v1), the two-colour Rado number R₂(S₃(c, k)) is the least positive integer N such that every red–blue colouring of [N] = {1, …, N} contains a monochromatic solution (x₁, x₂, z, y₁, y₀) ∈ [N]⁵, or ∞ if no such N exists. We prove: (1) R₂(S₃(c, k)) = ∞ whenever c ≢ k (mod 2); (2) on the diagonal, R₂(S₃(c, c)) = 12c + 13 for all c ≥ 0 and R₂(S₃(c, c)) = ⌊−12c/13⌋ + 1 for all c < 0; (3) for c ≡ k (mod 2), lower bounds R₂(S₃(c, k)) ≥ 5c + 5k + 11 (−1 ≤ c < k) and R₂(S₃(c, k)) ≥ 5c + 6k + 12 (−1 ≤ k < c), with matching upper bounds proved across the outer cones k ≥ 2c + 1 (c ≥ −1) and c ≥ 2k + 1 (k ≥ −1) via two-parameter label certificates; and (4) the exact boundary family R₂(S₃(−2, 2m)) = R₂(S₃(2m, −2)) = 10m + 5 for all m ≥ 0. In the remaining near-diagonal strip, the same lower-bound formulas agree with all 80 pairs (N ≤ 242) checked in an external SAT/DRAT run that is not bundled in the release archive, and remain conjectural. We also show that two-parameter certificates whose labels all satisfy 1 ≤ b ≤ 12 cannot prove the strip, and prove, for Regime A with 2 ≤ γ ≤ δ (δ = c + 1, γ = k − c), that in the reduced system a smallest blue element t ≤ 3δ + γ (with δ red) satisfies t ≤ 2δ.

Open question. Near-diagonal strip. Prove or refute Conjecture (in the paper) for c < k < 2c + 1 and k < c < 2k + 1 (c, k ≥ 0, c ≡ k (mod 2)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_two-colour-rado-numbers-chained-shifted.pdf |  | `c36bd074f1f51e33ba6b724eba5ccff0890c522628875e2894bb2ba2d01277f5` | [Zenodo](https://zenodo.org/records/25674314/files/Jung_2026_two-colour-rado-numbers-chained-shifted.pdf?download=1) |
| two-colour-rado-numbers-chained-shifted-reproduction-1.0.3.zip |  | `14e8516e1167d9be5ea2b57c5d15fa0be52c1bdd09bfc6b153b809009ae311b6` | [Zenodo](https://zenodo.org/records/25674314/files/two-colour-rado-numbers-chained-shifted-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `S3Rado.lean`: `'ChainedShiftedSchur.neg2_symmetry_restoration' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `s3rado_verify.c` (-O0, -O3): `SUMMARY 60/60 PASS_ALL FNV1A_64=b4b8f13c9ec8a911`
- `check_independent_s3rado.py` (-ISB, -ISBO): `SUMMARY 11/11 ALL_PASS`
- `s3rado_verify.py` (-ISB, -ISBO): `SUMMARY 60/60 PASS_ALL FNV1A_64=b4b8f13c9ec8a911`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25674314](https://doi.org/10.5281/zenodo.25674314) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25665211](https://doi.org/10.5281/zenodo.25665211) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618493](https://doi.org/10.5281/zenodo.25618493) |

## Cite

```bibtex
@misc{jung25618492,
  author = {Jung, Henry Chan},
  title = {Two-Colour Rado Numbers for a Chained Shifted Schur System},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25674314}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
