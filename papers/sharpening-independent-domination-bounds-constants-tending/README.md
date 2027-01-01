# Sharpening Independent Domination Bounds: Constants Tending to Two-Thirds for Maximum Degree at Least Six

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25867475](https://doi.org/10.5281/zenodo.25867475) · [All versions: 10.5281/zenodo.25867474](https://doi.org/10.5281/zenodo.25867474) · [Zenodo record](https://zenodo.org/records/25867475)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, independent domination, bounded maximum degree, discharging method, regular graphs

## Abstract

Let i(G) denote the independent domination number of a finite simple graph G of order n and size m with maximum degree Δ(G) ≤ Δ and no component isomorphic to K_(Δ, Δ). Answering the optimization remark following equation (20) in Cui and Lu (On independent domination of graphs with bounded maximum degree, arXiv:2612.48567v1), we prove that for every integer Δ ≥ 6, i(G) ≤ n - (m)/(Δ - c(Δ)), c(Δ) = (4Δ - 1)/(6Δ + 4), which strictly exceeds Cui and Lu’s constant 5/9 for all Δ ≥ 6 and tends to 2/3 as Δ → ∞, tripling the asymptotic excess over 1/2 from 1/18 to 1/6. For connected Δ-regular graphs H ≆ K_(Δ, Δ) (Δ ≥ 6), this yields sup_(H)i(H)/|V(H)| ≤ (3Δ² − 2Δ + 1)/(6Δ² + 1), improving Cui and Lu’s Corollary 4.4 bound (9Δ − 10)/(18Δ − 10) with exact numerator gap Δ(6Δ − 29) and tripling the asymptotic separation below Cho, Choi, and Park’s (Δ − 1)/(2Δ − 1) from 1/(36Δ) to 1/(12Δ) − O(Δ⁻²). At Δ = 5, using three rational star classes gives c₅ = 1077/1934 and the regular-graph bound 3758/8593 < 7/16. All bounds hold component-wise on K_(Δ, Δ)-free components, including at the boundary σ = 0 where |J| = 0. Finally, we establish two exact limits: K_(Δ − 1, Δ) enforces c ≤ 1 for all Δ ≥ 3, while inside the Cui–Lu discharging linear-program template (and only within that fixed charge-transfer template), the two-transfer J₁ bottleneck forces c^(⋆)(Δ) < 2/3. Methodologically, the exact algebraic inequalities are proved in Section 3 and replayed by a pure-integer Python script on finite ranges (Δ up to 100); the discharging framework is imported from Cui and Lu.

Open question. Can a local switching or charge-pooling lemma for pairs of J₁-witnesses x₁, x₂ with |Y(x₁)| = |Y(x₂)| = Δ − 1 break the 2 × J₁ barrier K^(⋆)(Δ) > 3 and push liminf_(Δ → ∞)c(Δ) strictly above 2/3 toward the K_(Δ − 1, Δ) ceiling c = 1?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_sharpening-independent-domination-bounds-constants-tending.pdf](Jung_2026_sharpening-independent-domination-bounds-constants-tending.pdf) | 116,650 | `d2a5e54176afb2ad2e33b2715b9d84cf58ed5798b1bb850e65f057a8139f5e26` | [Zenodo](https://zenodo.org/records/25867475/files/Jung_2026_sharpening-independent-domination-bounds-constants-tending.pdf?download=1) |
| sharpening-independent-domination-bounds-constants-tending-reproduction-1.0.0.zip | 132,109 | `11c09401cd2ad588164ffdc86e28b3ae301ba6a975d5f317136a289c83895181` | [Zenodo](https://zenodo.org/records/25867475/files/sharpening-independent-domination-bounds-constants-tending-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inddom-bounds-1.0.0.tex`, `verify_inddom_bounds.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_inddom_bounds.py` (-ISB, -ISBO): `PASS_ALL CUI-LU 2612.48567`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25867475](https://doi.org/10.5281/zenodo.25867475) |

## Cite

```bibtex
@misc{jung25867474,
  author = {Jung, Henry Chan},
  title = {Sharpening Independent Domination Bounds: Constants Tending to Two-Thirds for Maximum Degree at Least Six},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25867475}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
