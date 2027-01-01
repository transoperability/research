# Exact Algebraic Check of the Glide-Symmetric Effective Doublon Model: Crossovers, Sylvester Inertia, and Second-Order Boundary Residues

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25626646](https://doi.org/10.5281/zenodo.25626646) · [All versions: 10.5281/zenodo.25615019](https://doi.org/10.5281/zenodo.25615019) · [Zenodo record](https://zenodo.org/records/25626646)

**Keywords:** doublon bands, glide symmetry, Su-Schrieffer-Heeger chain, Sylvester inertia, Schrieffer-Wolff transformation, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We perform an exact rational check of the effective four-band doublon model of Peng, Huang, Ke, and Lee (arXiv:2612.00781v1) for two interacting bosons in a glide-symmetric superlattice, together with three small exact additions: (i) two strictly ordered crossovers separating the interior gap-minimum regime from the edge-decay regime below the bulk closing point; (ii) exact in-gap state counts on a finite L = 24 open chain via rational Sylvester inertia (on the tested grid g ∈ {0, 1/50, 1/20, 1/10, 1/5}, two in-gap modes below the closing point and none above when compensated, and none with physical boundary defects; near g_(c) the finite-size splitting exceeds the bulk gap and the count drops before the closing point); and (iii) the exact boundary-defect expulsion identity consistent with the absence of edge modes inside the effective model at the benchmark parameters. The bulk dispersion, gap closing, and chiral winding are credited to Zhang and Zhou (Phys. Rev. A 95, 061601(R), 2017) under the model’s parameter mapping. Finally, an exact second-order Schrieffer–Wolff projection of the two-boson Fock space on two open cells reproduces the effective chain with the second-order spin-exchange coupling rather than the local-block value, and confirms that the one-body boundary compensation is exact at leading order while leaving edge residues of order 4.35 × 10⁻⁴ (comparable to J₂) in both the diagonal entries and the boundary spin-exchange entries. This note is an exact check of the effective model rather than a resolution of an open problem.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_doublon-bands-effective.pdf](Jung_2026_doublon-bands-effective.pdf) | 90,345 | `345d7a14e2e04dee35e7552bf3fc73086c1bc1498df6d656261043a88cc6f5d2` | [Zenodo](https://zenodo.org/records/25626646/files/Jung_2026_doublon-bands-effective.pdf?download=1) |
| doublon-bands-effective-reproduction-1.0.1.zip | 125,981 | `e77a2767dea818dcda054b2af3d610382f2ba1a813f4e684c3eff4b1e84b9def` | [Zenodo](https://zenodo.org/records/25626646/files/doublon-bands-effective-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `doublon-bands-effective-1.0.1.tex`, `lean`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_doublon_bands_replay.c` (-O0, -O3): `SUMMARY: 6/6 PASS`
- `DoublonBands.lean`: `'DoublonBands.thm4_fock_36dim_partition_and_sw_benchmark' does not depend on any axioms`
- `check_independent_doublon_bands.py` (-ISB, -ISBO): `SUMMARY 9/9 PASS`
- `verify_doublon_bands_a.py` (-ISB, -ISBO): `OVERALL_STATUS: PASS`
- `verify_doublon_bands_b.py` (-ISB, -ISBO): `CANONICAL_DIGEST: 79ee0902bfa21a6603efaa832d19bdac8380bdfd16b7a6dcef356adfeeab4f2b`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626646](https://doi.org/10.5281/zenodo.25626646) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615020](https://doi.org/10.5281/zenodo.25615020) |

## Cite

```bibtex
@misc{jung25615019,
  author = {Jung, Henry Chan},
  title = {Exact Algebraic Check of the Glide-Symmetric Effective Doublon Model: Crossovers, Sylvester Inertia, and Second-Order Boundary Residues},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626646}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
