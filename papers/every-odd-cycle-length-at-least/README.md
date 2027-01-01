# Every Odd Cycle of Length at Least Five Admits a Two-Component Luce-Mixture Trisecant

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25404835](https://doi.org/10.5281/zenodo.25404835) · [All versions: 10.5281/zenodo.25404834](https://doi.org/10.5281/zenodo.25404834) · [Zenodo record](https://zenodo.org/records/25404835)

**Keywords:** Luce mixtures, discrete choice identification, trisecants, odd cycles, cycle dichotomy, interval arithmetic, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Every bipartite pair-augmentation graph admits exact pointwise collinearity (a K = 2 trisecant) for finite mixtures of two Luce decision-makers, whereas any graph containing a triangle K₃ unconditionally forbids non-trivial K = 2 trisecants on its triangle component. That leaves an immediate sharp question for Suleymanov’s (2026, arXiv:2612.24954v1) identification framework: do triangle-free odd cycles C₅, C₇, C₉, … inherit the triangle obstruction, or does K₃ stand alone? We prove the latter: every odd cycle C_(2m + 1) with m ≥ 2 admits a strictly positive, non-trivial K = 2 Luce-mixture trisecant for every convex parameter λ ∈ (0, 1) and an entire open interval of slope scales. Assigning vertex weight W > 1 to 2m − 1 consecutive vertices and weight v > 1 to the remaining two vertices, with a single monotone two-step run and alternating slopes elsewhere, collapses the cocycle equation identically across all m ≥ 2 to the single scalar equation Φ(W, v) = R(W, W)²R(v, v)/(R(v, W)R(W, v)) = 1. Pure-Fraction rational interval arithmetic certifies Φ(34, 2) > 1 > Φ(35, 2), isolating a root W_(*) ∈ (34, 35) that simultaneously generates valid trisecants on every C_(2m + 1) (m ≥ 2). Together with the triangle impossibility theorem, this completes a sharp dichotomy over all simple cycles C_(n) (n ≥ 3).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_every-odd-cycle-length-at-least.pdf |  | `0c260c78210cefa256df7e3e6fa5af648bbc3525b8d32138275b84a3998c203f` | [Zenodo](https://zenodo.org/records/25404835/files/Jung_2026_every-odd-cycle-length-at-least.pdf?download=1) |
| every-odd-cycle-length-at-least-reproduction-1.0.0.zip |  | `f2fc46f2a7b55741a93a24c5ec34fdd872f896755deeb85e0f929d6ced3269e8` | [Zenodo](https://zenodo.org/records/25404835/files/every-odd-cycle-length-at-least-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_odd_cycle_trisecants.py` (-ISB, -ISBO): `VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404835](https://doi.org/10.5281/zenodo.25404835) |

## Cite

```bibtex
@misc{jung25404834,
  author = {Jung, Henry Chan},
  title = {Every Odd Cycle of Length at Least Five Admits a Two-Component Luce-Mixture Trisecant},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25404835}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
