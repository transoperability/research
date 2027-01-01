# Exact Modulo 3^(59) Nonadecic Lift of the Generating Series y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) Opening Level of the Nonadecic Window and Block Upgrade to B = 3^(13)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25620594](https://doi.org/10.5281/zenodo.25620594) · [All versions: 10.5281/zenodo.25539730](https://doi.org/10.5281/zenodo.25539730) · [Zenodo record](https://zenodo.org/records/25620594)

**Keywords:** 3-adic, Catalan, Hensel, nonadecic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish the exact modulo 3⁵⁹ coefficient identity for y(σ) = (1 + σ/2 + 54Q(σ))^(1/2), opening the nonadecic window where the m = 19 term (v₃(c₁₉) = 55) enters for the first time. At shifted precision h − 3 = 56, the expansion around γ(σ) = (1 + σ/2)^(1/2) closes identically at m = 19 (0/120 mismatches), while truncating at m = 18 leaves exactly 25 mismatches starting at k = 38 with modulo-3 distribution (12, 0, 13)—completely vanishing along k ≡ 1 (mod 3). Over 𝔽₃, the Frobenius factorization Q₃(σ)¹⁹ = Q₃(σ)¹⁸Q₃(σ) produces 15 = 5 × 3 non-overlapping terms arranged in five width-3 blocks 9j + {2, 3, 4} (4 ≤ j ≤ 8, max shift 76, split (5, 5, 5)). Because the prior block size B = 3¹² fails the quadratic shift check modulo 3⁶¹ (defect 2 ⋅ 3⁶⁰), we upgrade to B = 3¹³ = 1,594,323, which passes P_(B)^(direct) = P_(B)^(quad) identically modulo 3⁶². Across the twin repunit tower 31 ≤ m ≤ 47 (evaluated by the bundled fast evaluator), the trajectories remain distinct through m = 45, coincide at m = 46 with common value 2 ⋅ 3⁵⁸ (v₃ = 58), and vanish modulo 3⁵⁹ at m = 47. An independent read-only verifier passes 97/97 exact checks in both normal and optimized modes.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-modulo-3-59-nonadecic-lift-reproduction-1.0.1.zip |  | `0f1e35c89c12884964d94da2b7be364fc6ddd84c1e48209dcada521ae3bd7239` | [Zenodo](https://zenodo.org/records/25620594/files/exact-modulo-3-59-nonadecic-lift-reproduction-1.0.1.zip?download=1) |
| Jung_2026_exact-modulo-3-59-nonadecic-lift.pdf |  | `7475134f9ee861e65c7fe4c8fc7eb4b7feda444522cdafa76ef38067aca6e4b1` | [Zenodo](https://zenodo.org/records/25620594/files/Jung_2026_exact-modulo-3-59-nonadecic-lift.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod14130386091738734504764811067_nonadecic.py` (-ISB, -ISBO): `passed=97 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25620594](https://doi.org/10.5281/zenodo.25620594) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25539731](https://doi.org/10.5281/zenodo.25539731) |

## Cite

```bibtex
@misc{jung25539730,
  author = {Jung, Henry Chan},
  title = {Exact Modulo 3^(59) Nonadecic Lift of the Generating Series y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) Opening Level of the Nonadecic Window and Block Upgrade to B = 3^(13)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25620594}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
