# The Second Enneacosic Level Modulo 3^(89): Full Interval Closure of Q243(σ)^(28), Expansion of Q9(σ)^(29), and the Final Exact Level of B18

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25777019](https://doi.org/10.5281/zenodo.25777019) · [All versions: 10.5281/zenodo.25493389](https://doi.org/10.5281/zenodo.25493389) · [Zenodo record](https://zenodo.org/records/25777019)

**Keywords:** 3-adic valuation, Hensel series, Catalan expansion, Wolstenholme congruence, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\endsloppypar

## Abstract

We advance the exact 3-adic Hensel power series y(σ) ≡ γ(σ) + 27 d(σ) through the second enneacosic level (m ≤ 29) modulo M_(Y) = 3⁸⁹ (reduced difference modulus M_(D) = 3⁸⁶), with full self-contained definitions and a pure-stdlib verifier (135/135 checks). Raising precision by one power of 3 from 3⁸⁸ answers both layer questions from the first enneacosic level inside the inspection window 0 ≤ k ≤ 119: lifting Q₈₁(σ)²⁸ mod 81 to Q₂₄₃(σ)²⁸ mod 243 closes the last two gaps {62, 68} at v₃ = 4 (162 and 81) and adds boundary terms {115,116} at v₃ = 4, achieving full contiguous closure 61/61 on [56,116] (split (20, 20, 21), valuation counts (9, 9, 34, 5, 4)); lifting the m = 29 layer to Q₉(σ)²⁹ mod 9 populates 28/60 nonzero coefficients on [58,117] (split (8, 10, 10), valuation counts (15, 13)) with 32 gaps in four blocks (and lifting further to Q₈₁(σ)²⁹ mod 81 fills all 8 residual gaps from mod 27 at v₃ = 3 for full 60/60 closure on the window [58,117]; index 118 is also nonzero (v₃ = 2), giving support 61 on [58,118]). The lower layer Q₆₅₆₁(σ)²⁷ mod 6561 stays closed at 58/58 on [54,111] with no new v₃ = 7 entry. On 0 ≤ k ≤ 119, truncating to m ≤ 29 gives 0/120 mismatches, omitting m = 29 gives 56/120 on [58,119], truncating to m ≤ 27 (omitting m = 28 and above) gives 63/120 on [56,119] (whereas omitting m = 28 alone gives 62/120 with split (21, 19, 22)), and truncating to m ≤ 26 gives 66/120 balanced (22, 22, 22) on [54,119]. Finally, 3⁸⁹ is the last exact level for the harmonic block-shift engine B₁₈ = 3¹⁸: its quadratic defect vanishes modulo 3⁸⁹ and equals 2 ⋅ 3⁸⁹ (mod 3⁹⁰).

Open question. (1) Does the reflection symmetry j ↔ B − j yield a closed elementary proof of v₃(B_(r)S₁(B_(r)) − B_(r)²e₂(B_(r))) = 5r − 1 for all r ≥ 2? (2) What determines the lone gap {112} and boundary entries {113,114} (v₃ = 8) in Q²⁷ mod 19683, and is there a closed formula for the upper support edges (114,117,121 for m = 27, 28, 29)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| second-enneacosic-level-modulo-3-89-reproduction-1.0.3.zip |  | `a17fb691d91be315f4af994241a72f7ac372cd6da0eff71a0d14c248876fbd0e` | [Zenodo](https://zenodo.org/records/25777019/files/second-enneacosic-level-modulo-3-89-reproduction-1.0.3.zip?download=1) |
| Jung_2026_second-enneacosic-level-modulo-3-89.pdf |  | `46b6c5bd288887533a33d0572b35a232580867d44c34c6b0baf4776150f7e0ab` | [Zenodo](https://zenodo.org/records/25777019/files/Jung_2026_second-enneacosic-level-modulo-3-89.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod2909321189362570808630465826492242446680483_enneacosic.py` (-ISB, -ISBO): `PASSED=135 FAILED=0 VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25777019](https://doi.org/10.5281/zenodo.25777019) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25773963](https://doi.org/10.5281/zenodo.25773963) |
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25762058](https://doi.org/10.5281/zenodo.25762058) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25493390](https://doi.org/10.5281/zenodo.25493390) |

## Cite

```bibtex
@misc{jung25493389,
  author = {Jung, Henry Chan},
  title = {The Second Enneacosic Level Modulo 3^(89): Full Interval Closure of Q243(σ)^(28), Expansion of Q9(σ)^(29), and the Final Exact Level of B18},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25777019}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
