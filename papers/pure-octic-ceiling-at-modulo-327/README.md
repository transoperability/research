# Pure-octic truncation and block constancy modulo 3textasciicircum(27)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25869072](https://doi.org/10.5281/zenodo.25869072) · [All versions: 10.5281/zenodo.25426122](https://doi.org/10.5281/zenodo.25426122) · [Zenodo record](https://zenodo.org/records/25869072)

**Keywords:** 3-adic valuation, Hensel lifting, Gauss factorial, octic truncation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the generating series y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) modulo 3²⁷ = 7,625,597,484,987 (delta modulus 3²⁴ = 282,429,536,481). From the closed form c_(m) = (−1)^(m − 1)3^(3m − 3)C_(m − 1)/2^(m − 1), we have v₃(c_(m)) = 3m − 3 + v₃(C_(m − 1)), so at modulus 3^(N) only terms with m < N/3 contribute; modulo 3²⁷ closes the two-level pure-octic window 3²⁶–3²⁷ immediately below the nonic (m = 9) threshold at 3²⁸. Exact Hensel extraction yields T₂₅ = 8 ⋅ 3²⁵, T₂₆ = 7 ⋅ 3²⁵, and T₂₇ = 2 ⋅ 3²⁶ = 5,083,731,656,658 (q₂₇ = 3²³), while T₂₈, T₂₉, T₃₀ ≡ 0 (mod 3²⁷) trivially from the factor 3^(k − 1). The octic multiplier satisfies c₈ = 5 ⋅ 3²² (mod 3²⁴) with c₉ ≡ c₁₀ ≡ 0 (mod 3²⁴). On the finite range 0 ≤ k < 120, the octic truncation matches direct Hensel inversion as an identity for Δ_(k) mod 3²⁴ (0 mismatches); omitting m = 8 yields 90 mismatches (earliest at k = 16), split 29/31/30 across k ≡ 0, 1, 2 (mod 3). For B = 3¹⁰ = 59,049, the Gauss-factorial product obeys P_(B)(rB) ≡ P_(B)(0) (mod 3²⁹) for all integers r (directly verified modulo 3³⁴ for r = 1, 2). Base block b_(base) = 122 (k = 366,367,368) is verified directly by Hensel inversion without the fast evaluator, while twin repunit tower levels m = 4–15 are reported as conditional fast-evaluator outputs (with m = 15 vanishing trivially modulo 3²⁷). All 61 exact checks pass in a pure standard-library verifier under both standard and -O modes.

Open question. What structural mechanism forces the 29/31/30 occupancy of t₈ mod 9?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| pure-octic-ceiling-at-modulo-327-reproduction-1.0.1.zip | 169,315 | `c7190abdd2b7673c3618731854f3da0696f672339b697a097565215a26edb037` | [Zenodo](https://zenodo.org/records/25869072/files/pure-octic-ceiling-at-modulo-327-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_pure-octic-ceiling-at-modulo-327.pdf](Jung_2026_pure-octic-ceiling-at-modulo-327.pdf) | 139,183 | `8b4bca3735496bbee36526d92bd40a124577ca512cc1053ce08bf6dfbb411a90` | [Zenodo](https://zenodo.org/records/25869072/files/Jung_2026_pure-octic-ceiling-at-modulo-327.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod7625597484987_octic.py` (-ISB, -ISBO): `ALL CHECKS PASSED: 61/61`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25869072](https://doi.org/10.5281/zenodo.25869072) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25426123](https://doi.org/10.5281/zenodo.25426123) |

## Cite

```bibtex
@misc{jung25426122,
  author = {Jung, Henry Chan},
  title = {Pure-octic truncation and block constancy modulo 3textasciicircum(27)},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25869072}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
