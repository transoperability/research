# Counterexamples, a Two-Phase Clamped Mechanism, and Sharper Lower Bounds for Differentially Private Facility Location

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25640988](https://doi.org/10.5281/zenodo.25640988) · [All versions: 10.5281/zenodo.25586227](https://doi.org/10.5281/zenodo.25586227) · [Zenodo record](https://zenodo.org/records/25640988)

**Keywords:** differential privacy, facility location, fairness, social welfare, exponential mechanism, lower bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the privacy–welfare–fairness tradeoffs for one-dimensional differentially private facility location studied by Fish, Gonczarowski, Tang, and Vadhan (FORC 2026, LIPIcs.FORC.2026.12; arXiv:2604.10443v1, 41 PDF pp.; page citations below refer to PDF page numbers, where printed equals PDF minus one). First, we show that Theorems 7.13 and 7.19 of for the widened-rank exponential mechanism ℳ_(p_(α^(*))) are false as stated: an inequality on p. 25 omits agents sitting inside the αm widening window, leading to a corrected decomposition (2p + 1) ⋅ FAIR + nαm. We exhibit valid counterexamples in 𝒞𝒯ℳ and 𝒮𝒫ℳ_(1/n)—namely a tightly spaced cluster D_(tight) inside [−αm/20, αm/20] (which achieves SWDIFF ≥ 0.45 m/ε with probability at least 1/2 for nε ≥ 2) and a mixed dataset D_(mix) with k = ⌊n/3⌋ agents evenly spaced on [−w, w], w = min (α^(*)m/40, h/2), and the remaining L, R points on uniform outer grids of step h = (m/2)/(max(L, R)) (achieving D_(mix) ∈ 𝒞𝒯ℳ and SWDIFF ≥ 0.108 m/ε with probability at least 39/79 for all odd n ≥ 15, ε ∈ (0, 1), nε ≥ 2). We also note that the inclusion 𝒞𝒯ℳ ⊂ 𝒮𝒫ℳ_(λ) requires λ ≥ 1/(n − 1) and can fail with ties (Theorem 6.7, p. 17). Second, adapting the localize–clamp structure of Karwa and Vadhan (there for (ε, δ)-DP confidence intervals; the pure ε-DP guarantee here is proved separately) and the welfare-score exponential mechanism of Gupta et al., we design a two-phase pure ε-DP mechanism ℳ_(2P): Phase 1 runs ℳ_(p_(α₁)) from with λ-adapted widening α_1 = min((1)/(2), (2)/(nε) + λ) (relying on the rank-tail bound of), and Phase 2 clamps D around the Phase 1 output and runs the exponential mechanism on social welfare. Conditionally on, this removes the extra max (1, ln (nλ)) factor on 𝒮𝒫ℳ_(λ) fairness (for λ ≥ 1/(n − 1), in the regime of) and removes the ln n factor from the Phase 2 welfare tail via pointwise clamping invariance and a one-dimensional convex Gibbs tail bound. Third, generalizing the endpoint-stack pair of to a 2t-flip pair, we prove that whenever (1-β)/(β) ≥ 2ε (so t ≥ 1) and λ n ≥ (2)/(ε)(1-β)/(β) + 2, every ε-DP mechanism incurs SWDIFF= ((mλ)/(ε)(1)/(β)) on 𝒮𝒫ℳ_(λ) with probability at least β; hence the extra 1/ε factor on mλ noted as a discrepancy in Section 8 of cannot be removed in that regime.

Open question. (1) Proving Phase 1’s rank-tail bound directly inside 𝒮𝒫ℳ_(λ) without invoking the stacked worst case of [cited in the paper]. (2) Upgrading the “for some β” lower bounds of [cited in the paper] to hold uniformly for every β ∈ (0, 1/3) without assuming tie-free continuity of D_(γ). (3) Extending the clamping-invariance approach to higher-dimensional Euclidean (ℓ₂) facility location, where radial directions rotate under clamping. Start here. Inspect code/check_independent_dp_facility.py (checks A–G, including D_(tight), D_(mix), and the 2t-flip pair) and compare with [cited in the paper].

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_counterexamples-two-phase-clamped-mechanism-sharper.pdf](Jung_2026_counterexamples-two-phase-clamped-mechanism-sharper.pdf) | 128,919 | `5c357f7603fb21c53f7d5262a08f5731d1d77f55fb81defe5f84befdd7daadd9` | [Zenodo](https://zenodo.org/records/25640988/files/Jung_2026_counterexamples-two-phase-clamped-mechanism-sharper.pdf?download=1) |
| counterexamples-two-phase-clamped-mechanism-sharper-reproduction-1.0.4.zip | 168,650 | `f9e8822c997e9f35193458464ba5628be3dc47963e8b7137f94ff211f64d7ec7` | [Zenodo](https://zenodo.org/records/25640988/files/counterexamples-two-phase-clamped-mechanism-sharper-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_vadhan_2604_10443.c` (-O0, -O3): `SUMMARY|TOTAL=230|FNV1A_64=7e89ba57f4dd7880`
- `vadhan_2604_10443_dp_facility_minimax.lean`: `'Vadhan260410443.thm16_group_privacy_failure_balance' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `check_independent_dp_facility.py` (-ISB, -ISBO): `ALL OK checks=7514`
- `verify_vadhan_2604_10443.py` (-ISB, -ISBO): `SUMMARY|TOTAL=230|FNV1A_64=7e89ba57f4dd7880`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25640988](https://doi.org/10.5281/zenodo.25640988) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25628048](https://doi.org/10.5281/zenodo.25628048) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618093](https://doi.org/10.5281/zenodo.25618093) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25609337](https://doi.org/10.5281/zenodo.25609337) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25586228](https://doi.org/10.5281/zenodo.25586228) |

## Cite

```bibtex
@misc{jung25586227,
  author = {Jung, Henry Chan},
  title = {Counterexamples, a Two-Phase Clamped Mechanism, and Sharper Lower Bounds for Differentially Private Facility Location},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25640988}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
