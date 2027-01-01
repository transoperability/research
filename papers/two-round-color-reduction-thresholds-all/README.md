# Explicit PiO Tables and Fact-Conditioned Profile Analysis for Two-Round Color Reduction Thresholds (Δ ≥ 4)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25617111](https://doi.org/10.5281/zenodo.25617111) · [All versions: 10.5281/zenodo.25570584](https://doi.org/10.5281/zenodo.25570584) · [Zenodo record](https://zenodo.org/records/25617111)

**Keywords:** distributed graph coloring, LOCAL model, two-round color reduction, round elimination, intermediate problem, constructive knockout, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study the largest input palette size m^(′) ≤ 2Δ for which a deterministic two-round m^(′)-to-(Δ + 1) color reduction exists in the LOCAL model on graphs of maximum degree Δ ≥ 4, addressing Section 7 of Kashyap, Huszár, Kerber, and Maus (arXiv:2612.21141v1, cs.DS, December 2026). The conjectured and previously reported threshold values are 8 for Δ = 4, 9 for Δ = 5, and Δ + 3 for all Δ ≥ 6 (cf. Zenodo 10.5281/zenodo.25529668, whose full text could not be retrieved for direct verification here); we make no priority claim over these values. This revised Version 1.0.3 separates unconditional constructive results from conditional counting arguments: (i) we publish explicit, self-contained _1.5Pi1.5 label tables under the true block semantics of Kashyap et al. (Lemma 10) for Δ = 4 (8 → 5, asymmetric profile (2, 2, 1)) and Δ = 5 (9 → 6, S₃-symmetric profile (2, 2, 2)), together with a complete two-round decoder valid on every graph of maximum degree at most Δ (one input color beyond the Δ + 3 palette attained by iterating the one-round step, in both cases), and give the classical two-step one-round procedure attaining Δ + 3 for all Δ ≥ 6; (ii) we prove a self-contained four-line arithmetic elimination of all k = 3 counting profiles for every Δ ≥ 6 and classify Δ = 5, k = 4 to the unique profile (2, 2, 2, 0), explicitly conditioned on the two counting axioms (Fact 1 and Fact 2) documented; and (iii) we supply dual exact integer Python/C99 verifiers, an independent checker sweeping Δ ≤ 40, and an Init-only Lean 4 source file (uncompiled in the build environment).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_two-round-color-reduction-thresholds-all.pdf |  | `83aedf10955aec292383ecdc44ac21ad69a2ea1c15c15484d2aaf3633d8fdcbe` | [Zenodo](https://zenodo.org/records/25617111/files/Jung_2026_two-round-color-reduction-thresholds-all.pdf?download=1) |
| two-round-color-reduction-thresholds-all-reproduction-1.0.3.zip |  | `8c67451f7a0672e6dabe285ef8f7400c4c3a34d45d89a5a27ac0125ea05c4123` | [Zenodo](https://zenodo.org/records/25617111/files/two-round-color-reduction-thresholds-all-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_two_round_color_reduction.c` (-O0, -O3): `ALL_PASS`
- `TwoRoundColorReduction.lean`: `'ExactTwoRoundColorReduction.thm12_exact_threshold_summary' depends on axioms: [propext, Quot.sound]`
- `check_independent_color_reduction.py` (-ISB, -ISBO): `RESULT 9/9 PASS`
- `verify_two_round_color_reduction.py` (-ISB, -ISBO): `ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25617111](https://doi.org/10.5281/zenodo.25617111) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25607138](https://doi.org/10.5281/zenodo.25607138) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25572532](https://doi.org/10.5281/zenodo.25572532) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25570585](https://doi.org/10.5281/zenodo.25570585) |

## Cite

```bibtex
@misc{jung25570584,
  author = {Jung, Henry Chan},
  title = {Explicit PiO Tables and Fact-Conditioned Profile Analysis for Two-Round Color Reduction Thresholds (Δ ≥ 4)},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25617111}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
