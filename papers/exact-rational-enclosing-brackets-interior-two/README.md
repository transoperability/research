# Exact Rational Enclosing Brackets for Interior Two-Point and Left-Clipped Regimes in Mean–MAD–Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25677395](https://doi.org/10.5281/zenodo.25677395) · [All versions: 10.5281/zenodo.25418683](https://doi.org/10.5281/zenodo.25418683) · [Zenodo record](https://zenodo.org/records/25677395)

**Keywords:** exact rational arithmetic, mean-MAD-variance, third-moment envelope, Stern-Brocot mediants, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The unified exact rational dispatcher of partitions bounded-support mean–MAD–variance triples (L, d, v) ∈ ℚ³ (with full mean absolute deviation d = 𝔼|X − μ|) into fourteen disjoint branches and emits denominator-optimal Stern–Brocot enclosing brackets on the strict interior right-endpoint branch. Two non-interior regimes remained uncertified: the interior two-point branch BELOW_EDGE_INTERIOR_2PT (P(v) > 0) with radical moment μ_3^2pt=2v√(v^2/d^2-v), and the left-clipped pocket LEFT_CLIPPED_D_GT_SL2 (D > S_(L)²). Here we supply radical-free support guards and exact rational certificates for both regimes. For BELOW_EDGE_INTERIOR_2PT with d ≤ R, we prove that the interior two-point law lies inside [0, 1] if and only if (v/d ≤ L) ∨ (v ≥ v_(2pt)^(L)), where v_(2pt)^(L) = L²d/(2L − d) (since d < 2LR < 2L ensures 2L > d), and we construct the unique minimum-denominator rational pair (ℓ_(ρ)^(*), u_(ρ)^(*)) enclosing =√(v(v-d^2)/d^2) inside (max (0, v/d − L), R − v/d), yielding 2vℓ_(ρ)^(*) ≤ μ₃^(2pt) ≤ 2vu_(ρ)^(*). Across the 233 BELOW_EDGE_INTERIOR_2PT points of the 1,230-point sweep, 228/228 feasible points receive verified brackets (43 with q_(max) ≤ 10,166 with 11 ≤ q_(max) ≤ 50) while 5 points fail left support (v < v_(2pt)^(L) with d > L). For all 13 LEFT_CLIPPED_D_GT_SL2 points (d > L), all 13 satisfy the necessary cap v ≤ d/2; the 9 EXCEEDS_V2PT_L points (v > v_(2pt)^(L)) are realizable on [0, 1], while the 4 REF_BELOW_EDGE points (v < v_(2pt)^(L)) are not realizable by any law on [0, 1].

Open question. Exact three-point dual brackets for the left-clipped pocket: Constructing explicit rational semiconvergent brackets for the true left-clipped three-point third-moment optimum on {0, x₂, x₃} across all 13 LEFT_CLIPPED_D_GT_SL2 points remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-rational-enclosing-brackets-interior-two.pdf |  | `6761224a2ed6b840cbef1a082209fa9697d3701e95bc9833df29877009dc487a` | [Zenodo](https://zenodo.org/records/25677395/files/Jung_2026_exact-rational-enclosing-brackets-interior-two.pdf?download=1) |
| exact-rational-enclosing-brackets-interior-two-reproduction-1.0.2.zip |  | `617e8d8474e537898a476829b5cf01e765d53365b55d0f029a9f7beeaa8ed3e9` | [Zenodo](https://zenodo.org/records/25677395/files/exact-rational-enclosing-brackets-interior-two-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_extended.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_extended.py` (-ISB, -ISBO): `SUMMARY PASSED=11 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677395](https://doi.org/10.5281/zenodo.25677395) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25508283](https://doi.org/10.5281/zenodo.25508283) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25418684](https://doi.org/10.5281/zenodo.25418684) |

## Cite

```bibtex
@misc{jung25418683,
  author = {Jung, Henry Chan},
  title = {Exact Rational Enclosing Brackets for Interior Two-Point and Left-Clipped Regimes in Mean–MAD–Variance Third-Moment Envelopes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677395}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
