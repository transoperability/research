# Exact Minimum-Distance Collapse and Griesmer–Adjacency Plateaus for Circular Mixed-Erasure Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25628977](https://doi.org/10.5281/zenodo.25628977) · [All versions: 10.5281/zenodo.25308929](https://doi.org/10.5281/zenodo.25308929) · [Zenodo record](https://zenodo.org/records/25628977)

**Keywords:** binary linear codes, mixed erasures, circular adjacency, Griesmer bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact length limits in the small-redundancy range r ≤ t + 1 + ⌈t/2⌉, and the first post-plateau lower bounds, for binary linear codes C ⊆ 𝔽₂^(n) capable of correcting any circular adjacent pair {i, (i + 1) mod n} together with any t ≥ 1 further erasures. Building on the mixed-erasure setting of Bhatnagar, Chakraborty, and Kumar, the t = 2 baseline (10.5281/zenodo.24880932), and an unpublished t = 3 companion technical note, we prove three universal results for arbitrary t ≥ 1. First, for n ≥ 2, a code succeeds if and only if d_(min)(C) ≥ t + 2 (for nontrivial codes k ≥ 1) and no weight-(t + 2) codeword contains a circular adjacent pair in its support; consequently, n_(max)^((t))(r) = r for all 1 ≤ r ≤ t + 1. Second, combining the Griesmer bound with the cycle independence number α(C_(n)) = ⌊n/2⌋ establishes a universal plateau n_(max)^((t))(r) = r + 1 across the entire range t + 2 ≤ r ≤ t + 1 + ⌈t/2⌉, realized by the [r + 1, 1, r + 1] repetition code. Third, beyond this plateau, a two-dimensional [n, 2, t + 3] code with n = t + 3 + ⌈(t + 3)/2⌉ yields n_(max)^((t))(r) ≥ r + 2 at r = t + 1 + ⌈(t + 3)/2⌉, which is one step above the plateau for odd t and two steps above it for even t; the [3m, 2, 2m] Plotkin codes with m = ⌈(t + 3)/2⌉ give an equal-block family at r = 3m − 2. The plateau arithmetic, the (t, r₀) = (1, 3) and (2, 4) obstructions (including the 120-cap hyperplane-complement reduction), the equal-block witnesses (t ≤ 8), and the unequal-block witnesses (t ≤ 10) are checked by a deterministic pure-integer script with negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-minimum-distance-collapse-griesmer-adjacency-reproduction-1.0.3.zip | 76,855 | `3c6c73d5ad2b05f247f5fd91dcd8e0543323c2392f1d2626c97c9ffdc2665832` | [Zenodo](https://zenodo.org/records/25628977/files/exact-minimum-distance-collapse-griesmer-adjacency-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_exact-minimum-distance-collapse-griesmer-adjacency.pdf](Jung_2026_exact-minimum-distance-collapse-griesmer-adjacency.pdf) | 62,035 | `49d2915e96b70293220d5303274b6009d9479e44c6101a666e1f95c2e73cf463` | [Zenodo](https://zenodo.org/records/25628977/files/Jung_2026_exact-minimum-distance-collapse-griesmer-adjacency.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CIRCULAR_GENERAL_T_PASS rep=8 plateau=30 t1_ex=1 t1_k4=1 t2_caps7=120 t2_k4_caps=15 plotkin=8 unequal=10`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25628977](https://doi.org/10.5281/zenodo.25628977) |
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25601853](https://doi.org/10.5281/zenodo.25601853) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547702](https://doi.org/10.5281/zenodo.25547702) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25308930](https://doi.org/10.5281/zenodo.25308930) |

## Cite

```bibtex
@misc{jung25308929,
  author = {Jung, Henry Chan},
  title = {Exact Minimum-Distance Collapse and Griesmer–Adjacency Plateaus for Circular Mixed-Erasure Codes},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25628977}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
