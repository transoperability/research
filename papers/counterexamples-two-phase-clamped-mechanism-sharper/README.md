# Two-Phase Clamped Mechanisms for Differentially Private Facility Location

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2026-12-28 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25706203](https://doi.org/10.5281/zenodo.25706203) · [All versions: 10.5281/zenodo.25586227](https://doi.org/10.5281/zenodo.25586227) · [Zenodo record](https://zenodo.org/records/25706203)

**Keywords:** differential privacy, facility location, fairness, social welfare, exponential mechanism, lower bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the privacy–welfare–fairness tradeoffs for one-dimensional differentially private facility location studied by Fish, Gonczarowski, Tang, and Vadhan (FORC 2026, LIPIcs.FORC.2026.12; arXiv:2604.10443v1, 41 PDF pp.; page citations below refer to PDF page numbers, where printed equals PDF minus one). First, we show that Theorems 7.13 and 7.19 of for the widened-rank exponential mechanism ℳ_(p_(α^(*))) are false as stated: an inequality on p. 25 omits agents sitting inside the αm widening window, leading to a corrected decomposition (2p + 1) ⋅ FAIR + nαm. We exhibit valid counterexamples in 𝒞𝒯ℳ and 𝒮𝒫ℳ_(1/n)—namely a tightly spaced cluster D_(tight) inside [−αm/20, αm/20] (which achieves SWDIFF ≥ 0.45 m/ε with probability at least 1/2 for nε ≥ 2) and a mixed dataset D_(mix) with k = ⌊n/3⌋ agents evenly spaced on [−w, w], w = min (α^(*)m/40, h/2), and the remaining L, R points on uniform outer grids of step h = (m/2)/(max(L, R)) (achieving D_(mix) ∈ 𝒞𝒯ℳ and SWDIFF≥ (37)/(340) m/ε with probability at least 39/79 for all odd n ≥ 15, ε ∈ (0, 1), nε ≥ 2). We also note that the inclusion 𝒞𝒯ℳ ⊂ 𝒮𝒫ℳ_(λ) requires λ ≥ 1/(n − 1) and can fail with ties (Theorem 6.7, p. 17). Second, adapting the localize–clamp structure of Karwa and Vadhan (there for (ε, δ)-DP confidence intervals; the pure ε-DP guarantee here is proved separately) and the welfare-score exponential mechanism of Gupta et al., we design a two-phase pure ε-DP mechanism ℳ_(2P): Phase 1 runs ℳ_(p_(α₁)) from with λ- and β-adapted widening α_1 = min((1)/(2), (2 + (2/β))/(nε) + λ) (proved directly inside 𝒮𝒫ℳ_(λ), without invoking, which is false as stated; see Remark), and Phase 2 clamps D around the Phase 1 output and runs the exponential mechanism on social welfare. Unconditionally, this removes the extra max (1, ln (nλ)) factor on 𝒮𝒫ℳ_(λ) fairness (with explicit constants 113 and 979 for λ ≥ 1/(n − 1), in the regime of) and removes the ln n factor from the Phase 2 welfare tail via pointwise clamping invariance and a one-dimensional convex Gibbs tail bound. Third, generalizing the endpoint-stack pair of to a 2t-flip pair, we prove that for λ ∈ [3/n, 1/4], whenever (1-β)/(β) ≥ 2ε (so t ≥ 1) and λ n ≥ (2)/(ε)(1-β)/(β) + 2, every ε-DP mechanism incurs SWDIFF≥ (1)/(16)(mλ)/(ε)(1)/(β) on 𝒮𝒫ℳ_(λ) with probability at least β; hence the extra 1/ε factor on mλ noted as a discrepancy in Section 8 of cannot be removed in that regime.

Open question. (1) Identifying the exact minimizing dataset in 𝒮𝒫ℳ_(λ) for Pr [p_(α) ≤ k] and sharpening the explicit tail constant 10 and constants 113/979 in Theorem (in the paper). (2) Upgrading the “for some β” lower bounds of [cited in the paper] to hold uniformly for every β ∈ (0, 1/3) without assuming tie-free continuity of D_(γ). (3) Extending the clamping-invariance approach to higher-dimensional Euclidean (ℓ₂) facility location, where radial directions rotate under clamping. Start here. Inspect code/check_independent_dp_facility.py (checks A–G, including D_(tight), D_(mix), and the 2t-flip pair) and compare with [cited in the paper].

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| counterexamples-two-phase-clamped-mechanism-sharper-reproduction-1.0.9.zip |  | `9ca83ca27cc1d1992b61e39b920ca75e62c6485369ba43d38ab78ce645c775d0` | [Zenodo](https://zenodo.org/records/25706203/files/counterexamples-two-phase-clamped-mechanism-sharper-reproduction-1.0.9.zip?download=1) |
| Jung_2026_counterexamples-two-phase-clamped-mechanism-sharper.pdf |  | `db1bb68d02468dcfe2cdd68c29c02a2fa42a93dd0eba1c3e5d08ee75aeaa0ed7` | [Zenodo](https://zenodo.org/records/25706203/files/Jung_2026_counterexamples-two-phase-clamped-mechanism-sharper.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_vadhan_2604_10443.c` (-O0, -O3): `SUMMARY|TOTAL=230|FNV1A_64=7e89ba57f4dd7880`
- `vadhan_2604_10443_dp_facility_minimax.lean`: `'Vadhan260410443.thm16_group_privacy_failure_balance' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `check_independent_dp_facility.py` (-ISB, -ISBO): `ALL OK checks=7120`
- `verify_vadhan_2604_10443.py` (-ISB, -ISBO): `SUMMARY|TOTAL=230|FNV1A_64=7e89ba57f4dd7880`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2026-12-28 | [10.5281/zenodo.25706203](https://doi.org/10.5281/zenodo.25706203) |
| 1.0.8 | 2026-12-28 | [10.5281/zenodo.25703181](https://doi.org/10.5281/zenodo.25703181) |
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25701161](https://doi.org/10.5281/zenodo.25701161) |
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25680698](https://doi.org/10.5281/zenodo.25680698) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25668873](https://doi.org/10.5281/zenodo.25668873) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25640988](https://doi.org/10.5281/zenodo.25640988) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25628048](https://doi.org/10.5281/zenodo.25628048) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618093](https://doi.org/10.5281/zenodo.25618093) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25609337](https://doi.org/10.5281/zenodo.25609337) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25586228](https://doi.org/10.5281/zenodo.25586228) |

## Cite

```bibtex
@misc{jung25586227,
  author = {Jung, Henry Chan},
  title = {Two-Phase Clamped Mechanisms for Differentially Private Facility Location},
  year = {2026},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25706203}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
