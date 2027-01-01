# Decoupling A3(5,3) = 18 from the (20,25) Split in K(1,5): Covering-Multiplicity Reduction and Certificate Reuse

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25308889](https://doi.org/10.5281/zenodo.25308889) · [All versions: 10.5281/zenodo.25308888](https://doi.org/10.5281/zenodo.25308888) · [Zenodo record](https://zenodo.org/records/25308889)

**Keywords:** covering codes, ternary codes, DRAT certificate, combinatorial reduction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In our companion study (, v1.0.2), a DRAT proof certifies A₃(5, 3) = 18 and excludes the (20, 25) split in the mixed binary-ternary covering code K(1, 5) over ℤ₂ × ℤ₃⁵. Here we separate the input and certificate dependencies of both claims and prove an elementary preprocessing reduction that eliminates the need for a separate (20, 25) SAT/DRAT check. Specifically: (i) A₃(5, 3) ≤ 18 depends solely on the distance-3 packing graph on ℤ₃⁵, whereas splits (m₀, 45 − m₀) with m₀ ≤ 19 are already excluded by the sphere-covering bound 11m₀ + m₁ < 243, leaving (20, 25) as the unique boundary case with covering excess Δ(C₀) ≤ 2; (ii) any point z ∈ ℤ₃⁵ covered with multiplicity μ(z) ≥ 3 forces Δ(C₀) ≥ 5 > 2 (verified across all 113 = 165 triples in B₁(0⁵)), so Δ(C₀) ≤ 2 implies μ(z) ≤ 2 everywhere and at most one distance-2 pair; and (iii) deleting one word from that pair yields a 19-word code of minimum distance 3, directly contradicting A₃(5, 3) = 18.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| decoupling-a3-5-3-18-from-reproduction-1.0.0.zip | 97,550 | `d221a90022a1b8b36d00f38483123d8382c36671ffdf99154ab0fbdb358560e7` | [Zenodo](https://zenodo.org/records/25308889/files/decoupling-a3-5-3-18-from-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_decoupling-a3-5-3-18-from.pdf](Jung_2026_decoupling-a3-5-3-18-from.pdf) | 91,449 | `ee89e50174651de303e442d35ac816c4defd9c9bb03f9ee838563c6c7bb90a38` | [Zenodo](https://zenodo.org/records/25308889/files/Jung_2026_decoupling-a3-5-3-18-from.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_k15_split_reduction.py` (-ISB, -ISBO): `VERIFICATION_OK: Z_3^5 overlaps, 165 triples (min excess 5), (20,25) reduction, and (5,18,3)_3 code verified.`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25308889](https://doi.org/10.5281/zenodo.25308889) |

## Cite

```bibtex
@misc{jung25308888,
  author = {Jung, Henry Chan},
  title = {Decoupling A3(5,3) = 18 from the (20,25) Split in K(1,5): Covering-Multiplicity Reduction and Certificate Reuse},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25308889}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
