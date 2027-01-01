# Two-Colour Rado Numbers for the Chained Shifted Schur System x1 + x2 + c = z, z + y1 + k = y0

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25618493](https://doi.org/10.5281/zenodo.25618493) · [All versions: 10.5281/zenodo.25618492](https://doi.org/10.5281/zenodo.25618492) · [Zenodo record](https://zenodo.org/records/25618493)

**Keywords:** Rado numbers, shifted Schur equations, Ramsey theory, colouring certificates, formal verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers c, k ∈ ℤ, consider the chained shifted Schur system S₃(c, k): x₁ + x₂ + c = z, z + y₁ + k = y₀ over the positive integers, where variables may repeat. Following Bakshi, Chandran, and Nanoti (arXiv:2612.38934v1), the two-colour Rado number R₂(S₃(c, k)) is the least positive integer N such that every red–blue colouring of [N] = {1, …, N} contains a monochromatic solution (x₁, x₂, z, y₁, y₀) ∈ [N]⁵, or ∞ if no such N exists. We prove: (1) R₂(S₃(c, k)) = ∞ whenever c ≢ k (mod 2); (2) on the diagonal, R₂(S₃(c, c)) = 12c + 13 for all c ≥ 0 and R₂(S₃(c, c)) = ⌊−12c/13⌋ + 1 for all c < 0; (3) for c ≡ k (mod 2), lower bounds R₂(S₃(c, k)) ≥ 5c + 5k + 11 (−1 ≤ c < k) and R₂(S₃(c, k)) ≥ 5c + 6k + 12 (−1 ≤ k < c), with matching upper bounds proved across the outer cones k ≥ 2c + 1 (c ≥ −1) and c ≥ 2k + 1 (k ≥ −1) via two-parameter label certificates; and (4) the exact boundary family R₂(S₃(−2, 2m)) = R₂(S₃(2m, −2)) = 10m + 5 for all m ≥ 0. In the remaining near-diagonal strip, the same lower-bound formulas agree with all 80 SAT/DRAT-checked pairs (N ≤ 242) and remain conjectural. We also show that two-parameter certificates with b ≤ 12 cannot close the strip and prove a smallest-blue reduction lemma bounding the first blue element by t ≤ 2γ.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-colour-rado-numbers-chained-shifted.pdf](Jung_2026_two-colour-rado-numbers-chained-shifted.pdf) | 101,700 | `414a21c05e6b15f0b181f90b6fe882a2f4933b9891c99aee1ee2a00b64de8e4f` | [Zenodo](https://zenodo.org/records/25618493/files/Jung_2026_two-colour-rado-numbers-chained-shifted.pdf?download=1) |
| two-colour-rado-numbers-chained-shifted-reproduction-1.0.0.zip | 264,006 | `f96478cbf10ada6bfa26b7b334c5c46dda361d91f2e6ef3b1b9823230e0feba3` | [Zenodo](https://zenodo.org/records/25618493/files/two-colour-rado-numbers-chained-shifted-reproduction-1.0.0.zip?download=1) |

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
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618493](https://doi.org/10.5281/zenodo.25618493) |

## Cite

```bibtex
@misc{jung25618492,
  author = {Jung, Henry Chan},
  title = {Two-Colour Rado Numbers for the Chained Shifted Schur System x1 + x2 + c = z, z + y1 + k = y0},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618493}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
