# Exact Nonadecic Closure Modulo 3^(61): Complete Modulo-27 Support and Third-Layer Equipartition Breaking

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-29 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25736170](https://doi.org/10.5281/zenodo.25736170) · [All versions: 10.5281/zenodo.25539532](https://doi.org/10.5281/zenodo.25539532) · [Zenodo record](https://zenodo.org/records/25736170)

**Keywords:** 3-adic Hensel series, Catalan numbers, nonadecic closure, modulo-27 support, modulo-81 support, equipartition breaking, harmonic sums, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We lift the exact coefficient identity for y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) to modulus 3⁶¹ = 127,173,474,825,648,610,542,883,299,603, the third and closing level of the pure nonadecic window at shifted precision h − 3 = 58. A short 3-adic valuation lemma (v₃(T_(k)) ≥ k − 1 for k ≥ 2, together with S₂ = −9/2 and S₃ = 69/4) establishes globally that 27 ∣ T_(k) and v₃(q_(k)) ≥ k − 4 for every k ≥ 2, closing both the all-k nonadecic truncation (1 ≤ m ≤ 19) modulo 3⁵⁸ (0/120 mismatches on the tested window 0 ≤ k < 120) and the global modulo-27 form of Q₂₇(σ). Truncating at m = 18 leaves exactly 66 mismatches on 0 ≤ k < 120 starting at k = 38, distributed (24, 16, 26) modulo 3 across the 25-term v₃ = 55 core (12, 0, 13), the 25-term v₃ = 56 lift (11, 6, 8), and the 16-term v₃ = 57 top layer (1, 10, 5) dominated by k ≡ 1 (mod 3). Modulo 27, Q₂₇(σ) = 10σ² + 20σ³ + 20σ⁴ + 24σ⁵ yields 38 nonzero terms in Q₂₇(σ)¹⁹ (mod 27) on [38, 77] (with degrees 78–95 vanishing identically modulo 27), leaving only two interior zero shifts, {46, 70}. Both the 15 unit terms (5, 5, 5) and the 18 valuation-1 terms (6, 6, 6) preserve exact modulo-3 equipartition, whereas the 5 valuation-2 terms split (2, 0, 3) (by residue class k mod 3), breaking the total split to (13, 11, 14). Lifting to Q₈₁(σ) = 10σ² + 47σ³ + 47σ⁴ + 51σ⁵ + 54σ⁶ fills both interior gaps (46 ↦ 27, 70 ↦ 54) and adds the tail term 78 ↦ 54, giving 41 nonzero terms on [38, 78] with a new v₃ = 3 layer split (1, 2, 0). One lift further, Q₂₄₃(σ)¹⁹ (mod 243) has 42 nonzero terms on [38, 80] with the single gap {79} and total split (14, 13, 15); from Q₈₁ onward through 3⁸ = 6561, the lift chain adds exactly one term at each level and restores exact total equipartition (15, 15, 15) modulo 3⁸ = 6561 (whereas Q₂₇ → Q₈₁ adds three terms, and extending through 3³³ shows that the gap {90} closes at e = 22, exact total equipartition returns at e = 28 with (22, 22, 22) on 66 terms, and empty layers occur at v₃ = 12, 14, 20, 24, 29). The block size B = 3¹³ = 1,594,323 satisfies BS₁ − B²e₂ ≡ 2 ⋅ 3⁶⁴ (mod 3⁶⁶) (exact valuation 64) and P_(B)^(direct) − P_(B)^(quad) ≡ 6 ⋅ 3⁶⁴ (mod 3⁶⁶) (exact valuation 65). Along the twin repunit tower 44 ≤ m ≤ 49, the verifier’s shifted-factorial extractor ỹ_(k) (sanity-checked against y_(k) at k ∈ {70, 85,119}) reports extractor coincidence at m = 48 with common extractor value 2 ⋅ 3⁶⁰ (v₃ = 60) and vanishing at m = 49. A standalone read-only verifier passes 135/135 exact checks identically in both normal and optimized modes.

Open question. Does the exact (5, 5, 5) and (6, 6, 6) equipartition of the v₃ = 0 and v₃ = 1 layers in Q₂₇(σ)¹⁹ (mod 27) extend to a closed-form congruence when lifting to the next truncation window (m = 20) at 3⁶²? Likewise, the interior gap {90} closes at e = 22 and total modulo-3 equipartition returns at e = 28 with (22, 22, 22) on 66 terms (Table (in the paper)): is there a structural reason for the 20-layer restoration gap e = 8 → 28 and for the empty layers at v₃ = 12, 14, 20, 24, 29, and where does …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-nonadecic-closure-modulo-3-61.pdf |  | `55a003866d65f571a1c7dc68128f7a3c336ed6301c8305b0c752ec70a9f43aa1` | [Zenodo](https://zenodo.org/records/25736170/files/Jung_2026_exact-nonadecic-closure-modulo-3-61.pdf?download=1) |
| exact-nonadecic-closure-modulo-3-61-reproduction-1.0.7.zip |  | `c097e4f1ee5dadcfa99e00704546df59e9dce71e909ff499133739f2757e8f6d` | [Zenodo](https://zenodo.org/records/25736170/files/exact-nonadecic-closure-modulo-3-61-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod127173474825648610542883299603_nonadecic.py` (-ISB, -ISBO): `passed=135 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25736170](https://doi.org/10.5281/zenodo.25736170) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25720276](https://doi.org/10.5281/zenodo.25720276) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25705850](https://doi.org/10.5281/zenodo.25705850) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25691872](https://doi.org/10.5281/zenodo.25691872) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25675586](https://doi.org/10.5281/zenodo.25675586) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25668048](https://doi.org/10.5281/zenodo.25668048) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25627789](https://doi.org/10.5281/zenodo.25627789) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25539533](https://doi.org/10.5281/zenodo.25539533) |

## Cite

```bibtex
@misc{jung25539532,
  author = {Jung, Henry Chan},
  title = {Exact Nonadecic Closure Modulo 3^(61): Complete Modulo-27 Support and Third-Layer Equipartition Breaking},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25736170}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
