# A ten-good obstruction to balanced favorite-pinned EFX0 allocations

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2026-12-26 · Preprint · 17 pages

[Version DOI: 10.5281/zenodo.25644346](https://doi.org/10.5281/zenodo.25644346) · [All versions: 10.5281/zenodo.24706570](https://doi.org/10.5281/zenodo.24706570) · [Zenodo record](https://zenodo.org/records/25644346)

**Keywords:** fair division, indivisible goods, envy-freeness up to any good, additive valuations, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Alkassar, Fouz and Mehlhorn’s four-favorite construction has a prescribed-size obstruction at ten goods: an explicit four-agent additive profile M has no favorite-pinned EFX₀ allocation of shape (2, 2, 3, 3) (all 1,080 candidates fail), despite having 4,404 complete EFX₀ allocations (1,392 unpinned of shape (2, 2, 3, 3)). Classifying all 4,096 favorite-pinned allocations proves without search that exactly 18 are EFX₀, all of shape (2, 2, 2, 4); the same 18 survive under unique-favorite perturbation M_(strict), and appending zero-valued goods extends the balanced obstruction to all m ≥ 10 (while m = 9 restores (2, 2, 2, 3)). A separate profile has 334 complete EFX₀ allocations, each isolating good 0, and the ten-good census counts 64,344 canonical regions (vs. 36,152 at m = 9). Switching to positive-value EFX restores 1,152 favorite-pinned allocations for M and M_(strict) (528 of shape (2, 2, 3, 3)); however, strictly positive profiles M₊^((m)) = (m − 4)M^((m)) + 1_(4 × m) and M_(+, strict)^((m)) (where EFX₀ and positive-value EFX coincide) admit only the 12 favorite-pinned allocations with π(1) ≠ 5, all of shape (2, 2, 2, m − 6), obstructing balanced shapes for all m ≥ 10. At six goods, four partitions form a cover of the entire nonincreasing cone 𝒟₆ whose cardinality 4 is proved globally minimum across all 4⁶ = 4,096 allocations; at seven goods, the minimum cover cardinality jumps to 7 over the binary nonincreasing subcone 𝒟₇^(bin) (no 4, 5, or 6 of the 4⁷ = 16,384 allocations suffice, and an explicit 7-allocation cover H₇ is inclusion-minimal), forcing at least 7 allocations for any cover of 𝒟₇. The canonical branch/cube census and positive-value EFX contrast are extended in closed form to all m ≥ 4 and m ≥ 10, respectively. Complete EFX₀ existence for arbitrary four-agent ten-good profiles was claimed by Li on 22 December 2026 (partially computer-assisted, not yet independently verified); the obstruction above shows that any such allocation must abandon either the favorite pinning or the balanced shape.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| balanced-favorite-pinned-efx-reproduction-1.0.9.zip | 227,854 | `cf85ee24a63904e8e2bf74e17c45f26ac4dcb3ffafa676d693f4b4748a438426` | [Zenodo](https://zenodo.org/records/25644346/files/balanced-favorite-pinned-efx-reproduction-1.0.9.zip?download=1) |
| [Jung_2026_balanced-favorite-pinned-efx.pdf](Jung_2026_balanced-favorite-pinned-efx.pdf) | 186,170 | `b8db8f388ce46a377ba0f81d39c3a3773f0414f15e16ba1bfbf5a678aaa1235c` | [Zenodo](https://zenodo.org/records/25644346/files/Jung_2026_balanced-favorite-pinned-efx.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `PREDICTIONS.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_efx4_m10_20261201.py` (-ISB, -ISBO): `ALL STANDALONE VERIFICATIONS PASSED in 0.15s`
- `verify_global_min_cover_and_general_m_20261215.py` (-ISB, -ISBO): `POS_SWITCH_GENERAL_PASS counts={10: (1152, 912), 11: (4608, 4320)}`
- `verify_m6_cover_and_efx_switch_20261214.py` (-ISB, -ISBO): `M6_COVER_AND_EFX_SWITCH_PASS bin_noninc=2401 lcg_noninc=2000 min_witnesses=4/4 pos_efx_pinned=1152 pos_efx_2233=528 nega`
- `verify_m7_binary_min_cover_20261215.py` (-ISB, -ISBO): `ALL M=7 BINARY COVER VERIFICATIONS PASSED`
- `verify_pinned_classification_20261214.py` (-ISB, -ISBO): `PINNED_CLASSIFICATION_PASS pinned_m10=18 pinned_strict=18 k_counts=4,4,6,4 m10_shapes=288,2724,1392 strict_shapes=46,790`
- `verify_strictly_positive_obstruction_20261215.py` (-ISB, -ISBO): `STRICTLY_POSITIVE_OBSTRUCTION_PASS m10=12 m10_strict=12 k_counts=2,4,4,2 m11=12 m11_strict=12 family_m12_15_20=12,12,12 `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2026-12-26 | [10.5281/zenodo.25644346](https://doi.org/10.5281/zenodo.25644346) |
| 1.0.8 | 2026-12-26 | [10.5281/zenodo.25638759](https://doi.org/10.5281/zenodo.25638759) |
| 1.0.7 | 2026-12-23 | [10.5281/zenodo.25554857](https://doi.org/10.5281/zenodo.25554857) |
| 1.0.6 | 2026-12-23 | [10.5281/zenodo.25535162](https://doi.org/10.5281/zenodo.25535162) |
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25235628](https://doi.org/10.5281/zenodo.25235628) |

## Cite

```bibtex
@misc{jung24706570,
  author = {Jung, Henry Chan},
  title = {A ten-good obstruction to balanced favorite-pinned EFX0 allocations},
  year = {2026},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25644346}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
