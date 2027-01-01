# Exact Modulo 3^(58) Octadecic Lift of the Generating Series y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) Closing Level of the Three-Level Pure-Octadecic Window 3^(56)–3^(58)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25669763](https://doi.org/10.5281/zenodo.25669763) · [All versions: 10.5281/zenodo.25541973](https://doi.org/10.5281/zenodo.25541973) · [Zenodo record](https://zenodo.org/records/25669763)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact modulo, octadecic lift, generating series

## Abstract

We establish the exact modulo 3⁵⁸ coefficient identity for y(σ) = (1 + σ/2 + 54Q(σ))^(1/2), closing the three-level pure-octadecic window 3⁵⁶–3⁵⁸. At shifted precision h − 3 = 55, the expansion around γ(σ) = (1 + σ/2)^(1/2) terminates at m = 18 for every k ≥ 0 (with 0/120 mismatches on 0 ≤ k < 120), whereas truncating at m = 17 leaves 76 mismatches on 0 ≤ k < 120 starting at k = 36 with near-symmetric modulo-3 split (25, 26, 25). Since v₃(c₁₈) = 52 gives residual precision 55 − 52 = 3, the full octadecic perturbation is governed by Q₂₇(σ)¹⁸ mod 27, which displays a stratified 31-term support (split (13, 9, 9), max shift 72): five units (v₃ = 0), six secondary terms (v₃ = 1), and twenty tertiary terms (v₃ = 2), reviving the indices k = 42, 66 (cancelled modulo 9 at 3⁵⁷) as 18 (mod 27). For block size B = 3¹², the quadratic balance BS₁ ≡ B²e₂ holds modulo 3⁵⁹ and breaks for the first time modulo 3⁶⁰ with exact defect 2 ⋅ 3⁵⁹, while P_(B)^(direct) = P_(B)^(quad) (mod 3⁶⁰) remains exact. Across the twin repunit tower 31 ≤ m ≤ 46, exact coincidence shifts to m = 45 with common value 3⁵⁷ and vanishes at m = 46. A standalone read-only verifier passes 98/98 exact checks identically in normal and optimized modes, including explicit divisibility-by-27 guards, direct-recurrence checks through y₃₆₈, and three data-mutation negative controls.

Open question. At 3⁵⁹, where the nonadecic term m = 19 enters with v₃(c₁₉) = 55, what is the exact 𝔽₃-support of Q₃(σ)¹⁹ mod 3 (which can be computed by hand via Frobenius, Q₃¹⁹ = (Q₃⁹)²Q₃) and how does it interact with the m = 18 term modulo 81?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-modulo-3-58-octadecic-lift-reproduction-1.0.2.zip |  | `31af7d37d7362b40b54102ee09e79d04609c9837061fef080070a32ea3c26164` | [Zenodo](https://zenodo.org/records/25669763/files/exact-modulo-3-58-octadecic-lift-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-modulo-3-58-octadecic-lift.pdf |  | `0c4ff90deb78bfee42a18030c28c52a301ec2bb1a23340eadd492df44c6bf7da` | [Zenodo](https://zenodo.org/records/25669763/files/Jung_2026_exact-modulo-3-58-octadecic-lift.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod4710128697246244834921603689_octadecic.py` (-ISB, -ISBO): `passed=98 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25669763](https://doi.org/10.5281/zenodo.25669763) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25623846](https://doi.org/10.5281/zenodo.25623846) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25541974](https://doi.org/10.5281/zenodo.25541974) |

## Cite

```bibtex
@misc{jung25541973,
  author = {Jung, Henry Chan},
  title = {Exact Modulo 3^(58) Octadecic Lift of the Generating Series y(σ) = (1 + σ/2 + 54 Q(σ))^(1/2) Closing Level of the Three-Level Pure-Octadecic Window 3^(56)–3^(58)},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25669763}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
