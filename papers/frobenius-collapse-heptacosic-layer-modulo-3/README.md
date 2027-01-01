# Complete support modulo 243 and exact closure of a 3-adic series

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2027-01-02 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25870580](https://doi.org/10.5281/zenodo.25870580) · [All versions: 10.5281/zenodo.25540196](https://doi.org/10.5281/zenodo.25540196) · [Zenodo record](https://zenodo.org/records/25870580)

**Keywords:** 3-adic numbers, Hensel lift, Catalan numbers, Frobenius endomorphism, heptacosic layer, mod-243 support, shift-lifting, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We advance the 3-adic Catalan expansion of y(σ) = (1 + σ/2 + 54Q(σ))^(1/2) to the heptacosic (m = 27 = 3³) window at M_(Y) = 3⁸² (1330279464729113309844748891857449678409) and defect modulus M_(D) = 3⁷⁹ (49269609804781974438694403402127765867) over 0 ≤ k ≤ 119. Three structural milestones coincide at this level. First, c₂₇ enters with v₃(c₂₇) = 78 and u₃(c₂₇) = 2 (while c₂₈ ≡ 0 (mod M_(D))), and by the Frobenius endomorphism in characteristic 3 its leading power collapses to Q₃(σ)²⁷ ≡ σ⁵⁴ + 2σ⁸¹ + 2σ¹⁰⁸ (mod 3)—only 3/55 nonzero terms on [54,108] (multiplying γ(σ)⁻⁵³ in the m = 27 term). On [0,119], the heptacosic sum (m ≤ 27) reproduces d_(k) = ((y_(k) − γ_(k)) mod M_(Y))/27 modulo M_(D) = 3⁷⁹ with 0/120 mismatches, whereas m ≤ 26 leaves 33/120 mismatches on [54,119] with uniform mod-3 split (11, 11, 11). Second, lifting the pentacosic layer to modulo 243 closes the final singleton gap k = 73 at 162 = 2 ⋅ 3⁴ (v₃ = 4), achieving complete 54/54 full support of Q₂₄₃(σ)²⁵ mod 243 on [50,103]. Lifting further to modulo 729 preserves full support for Q₇₂₉²⁶ (58/58) while leaving only the singleton gap {56} in Q₇₂₉²⁷ (57/58), and lifting to modulo 2187 closes that final gap at 729 (v₃ = 6) to give full support for Q₂₁₈₇²⁷ (58/58), Q₂₁₈₇²⁶ (59/59), and Q₂₁₈₇²⁵ (57/57). Third, Q₉(σ)²⁶ mod 9 recovers 9 of the 13 gaps from modulo 3, leaving {81, 85, 89, 93}. Lifting further, full support persists modulo 6561 (for Q₆₅₆₁^(25, 26, 27)), while modulo 19683 the window of Q₁₉₆₈₃²⁷ widens to [54,114] with 60/61 nonzero terms and a single new gap {112}. We prove that for every r ≥ 2 and B = 3^(r), the quadratic shift defect satisfies v₃(BS₁(B) − B²e₂(B)) = 5r − 1 (so at B = 3¹⁷ = 129140163, the defect has exact valuation 84, vanishing modulo 3⁸³ and 3⁸⁴); its fast evaluator (cross-checked against the direct series only at k ∈ {74, 97,119}) outputs base block n = 122 (d₈₁ = (2, 1, 1)) and twin repunit tower values for 62 ≤ m ≤ 70, where the m = 68 outputs split by 3⁸¹ and the m = 69 outputs both equal 3⁸¹ (mod 3⁸²); these large-k values are evaluator outputs, unverified outside the evaluator as values of y_(k). All 136/136 exact integer checks pass with deterministic dual-mode output and CLI mutation controls.

Open question. Open: (1) Find a closed-form algebraic origin for the combination S = (P + 2ρ)/4 built from the quadratic factor of (in the paper). (2) Describe, for general s, the top exponent and the gap set of Q_(3^(s))(σ)²⁷. Start here: Run verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py (also check --mutate 1, 2, 3) to replay all 136 checks, including jacobian_det_neg16, qk_closed_form_mod_MD, Q6561_27_support, Q19683_27_gaps, and B17_defect_v3_84.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_frobenius-collapse-heptacosic-layer-modulo-3.pdf](Jung_2026_frobenius-collapse-heptacosic-layer-modulo-3.pdf) | 172,980 | `0090bc0926c0aa718413b2135a24011e2c1e48590ffe6b9a09e07178bbc98d07` | [Zenodo](https://zenodo.org/records/25870580/files/Jung_2026_frobenius-collapse-heptacosic-layer-modulo-3.pdf?download=1) |
| frobenius-collapse-heptacosic-layer-modulo-3-reproduction-1.0.7.zip | 211,762 | `5dafda563c96cf22b3b45c2849758ecf1b95b433c601b8dd2438a5354d3c304a` | [Zenodo](https://zenodo.org/records/25870580/files/frobenius-collapse-heptacosic-layer-modulo-3-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod1330279464729113309844748891857449678409_heptacosic.py` (-ISB, -ISBO): `passed=136 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2027-01-02 | [10.5281/zenodo.25870580](https://doi.org/10.5281/zenodo.25870580) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25740694](https://doi.org/10.5281/zenodo.25740694) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25695306](https://doi.org/10.5281/zenodo.25695306) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25680778](https://doi.org/10.5281/zenodo.25680778) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25669448](https://doi.org/10.5281/zenodo.25669448) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25615190](https://doi.org/10.5281/zenodo.25615190) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25540197](https://doi.org/10.5281/zenodo.25540197) |

## Cite

```bibtex
@misc{jung25540196,
  author = {Jung, Henry Chan},
  title = {Complete support modulo 243 and exact closure of a 3-adic series},
  year = {2027},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25870580}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
