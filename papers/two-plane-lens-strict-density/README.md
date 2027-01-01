# How a Decreasing Surface Density Limits Time-Delay Matching in Two-Plane Lenses

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25750244](https://doi.org/10.5281/zenodo.25750244) · [All versions: 10.5281/zenodo.25731867](https://doi.org/10.5281/zenodo.25731867) · [Zenodo record](https://zenodo.org/records/25750244)

**Keywords:** two-plane gravitational lensing, mass-sheet degeneracy, time-delay rigidity, Plummer lens, Bernstein polynomials, interval arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\endsloppypar

## Abstract

For a specified pair of Plummer lenses, we ask how well an image-preserving change of the deflections can disguise a change in the Hubble constant from 67.3 to 73.0. We use two image pairs at three source positions and allow one additive clock offset per pair. We consider increasing odd rational maps h of reduced degree at most seven, with no real poles and h(t) = t + O(1/t) at infinity. Each image pair has its own adjustable additive offset, common to the three source positions. This design is distinct from experiments that fix two zeros in advance. Under nonnegative radial deflections on both planes together with increasing cumulative projected mass and decreasing surface density in both lenses, we minimize the larger of the two within-pair ranges of the dimensionless delay residuals, denoting the infimum by Γ_(both); Γ₁ denotes the same infimum under the basic deflection conditions plus nonincreasing surface density on the first lens alone, and Γ_(basic) denotes the infimum under the basic deflection conditions alone, so Γ_(basic) ≤ Γ₁ ≤ Γ_(both). We give a computer-assisted enclosure 6.39265808 × 10⁻¹¹ < Γ₁ ≤ Γ_(both) < 6.39265811 × 10⁻¹¹. An explicit rational map realizes the upper bound, R(h) < 6.39265811 × 10⁻¹¹, while satisfying both increasing projected mass and decreasing surface density in both lenses. Compared with the basic model under deflection constraints alone (rounded upper bound 3.66 × 10⁻¹⁴, i.e., at most 3.665 × 10⁻¹⁴), the optimal residual range increases by a factor exceeding 1,744. The result concerns a fixed lens and sampling design and makes no claim of an actual Hubble-constant estimate. Independent re-implementation of the computer-assisted proof remains pending.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| two-plane-lens-strict-density-reproduction-1.0.3.zip |  | `b77ba16872550516ac6fc9d5a0e8f54312fe77b98992cdf1a8e5489d2562bbf2` | [Zenodo](https://zenodo.org/records/25750244/files/two-plane-lens-strict-density-reproduction-1.0.3.zip?download=1) |
| Jung_2026_two-plane-lens-strict-density.pdf |  | `de51f476c37455eeef13e7610ceffb4d89beb7a7fa46d5ce46f98924f473ee83` | [Zenodo](https://zenodo.org/records/25750244/files/Jung_2026_two-plane-lens-strict-density.pdf?download=1) |

## Machine check before release

- `broad.cpp` (-O0, -O3): `chart 3 visits 973 bad 0 pos 0 skips 0 edge 0`
- `controls.cpp` (-O0, -O3): `four repeated-row controls passed`
- `narrow.cpp` (-O0, -O3): `part 5 total 577 physical 173 regular 116 unresolved 0`
- `strict.cpp` (-O0, -O3): `6.3926580900000006e-11 152507 visits 76254 leaves PASS`
- `action.py` (-IB, -IBO): `PASS independent action calculation (numerical)`
- `audit.py` (-IB, -IBO): `Complete, no unresolved boxes.`
- `ladder.py` (-IB, -IBO): `near mass derivative numerator at s^2=5 [-82984746328006, -82984635420161] negative`
- `precision.py` (-IB, -IBO): `upper per-lag threshold 1.4733763383664383e-11 relative to CR change [9.5747474998812e-10, 9.5747474998812e-10] one-day `
- `upper.py` (-IB, -IBO): `PASS: strict seven, range < 6.39265811e-11`
- `verify_all.py` (-IB, -IBO): `PASS read-only verification`
- `verify_rule.py` (-IB, -IBO): `PASS: sixteen rational moment identities`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25750244](https://doi.org/10.5281/zenodo.25750244) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25738763](https://doi.org/10.5281/zenodo.25738763) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25735654](https://doi.org/10.5281/zenodo.25735654) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25731868](https://doi.org/10.5281/zenodo.25731868) |

## Cite

```bibtex
@misc{jung25731867,
  author = {Jung, Henry Chan},
  title = {How a Decreasing Surface Density Limits Time-Delay Matching in Two-Plane Lenses},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25750244}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
