# Sharp derivative-span bounds and lossless Holevo compression for multi-component optical aperture synthesis

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25547806](https://doi.org/10.5281/zenodo.25547806) · [All versions: 10.5281/zenodo.25288423](https://doi.org/10.5281/zenodo.25288423) · [Zenodo record](https://zenodo.org/records/25547806)

**Keywords:** Optical aperture synthesis, Holevo bound, Uhlmann curvature, derivative span, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In single-photon optical aperture synthesis for a binary point source (K = 2) in two spatial-frequency dimensions (D = 2), the state and its first-order parameter derivatives lie in a subspace of dimension at most four regardless of the number of receiving stations M. Here we resolve the open multi-component generalization for arbitrary K ≥ 1 point sources, D ≥ 1 spatial-frequency dimensions, and M ≥ 1 stations. In the phase-referenced (relative) frame with one component fixed at the phase origin, the derivative span 𝒟_(K)^(rel) has complex dimension at most min {M, (D + 1)K − D}, while in the unreferenced (absolute) frame 𝒟_(K)^(abs) has dimension at most min {M, (D + 1)K}. When the station coordinates lie in an affine subspace of dimension D_(aff) ≤ D—for instance, a collinear planar array (D = 2, D_(aff) = 1)—the relative bound collapses to min {M, (D_(aff) + 1)K − D_(aff)} (2K − 1 for collinear arrays), and coincident components reduce K to the number of distinct offsets (in the relative frame, a companion coinciding with the reference still contributes its D offset derivatives). By exponential-polynomial linear independence on ℝ^(D), the general bounds are sharp for all K, D, M ≥ 1, and the affine-subspace bounds are sharp for every D_(aff) ≥ 1 (if D_(aff) = 0 the rank is 1). Moreover, for any number of parameters and any positive-definite weight matrix, projecting onto 𝒟_(K) preserves the symmetric logarithmic derivative Fisher matrix J, the Uhlmann curvature matrix U, the quantumness ℛ, and the exact Holevo Cramér–Rao bound H(θ; W) without loss. A pure-rational Gaussian-integer verifier over ℚ(i) confirms exact rank saturation for K = 1, …, 6 (1, 4, 7, 10, 13, 16 relative; 3, 6, 9, 12, 15, 18 absolute), collinear collapse (1, 3, 5, 7 for K = 1, …, 4), and exact algebraic invariance of all 36 entries of J and U on a K = 3, M = 10, r = 7 witness.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_kcomp-aperture-derivative-span.pdf](Jung_2026_kcomp-aperture-derivative-span.pdf) | 108,402 | `41fa330954604bf814b823686271222d0a421e826f41703a403a33adb22ba59f` | [Zenodo](https://zenodo.org/records/25547806/files/Jung_2026_kcomp-aperture-derivative-span.pdf?download=1) |
| kcomp-aperture-derivative-span-reproduction-1.0.1.zip | 120,141 | `318f5366f50facff01f18e084c41763838392b83735dfdb865f4b713eda31dce` | [Zenodo](https://zenodo.org/records/25547806/files/kcomp-aperture-derivative-span-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `RELEASE_REPLAY_PASS checks=40 fails=0 rel_K1_6=[1, 4, 7, 10, 13, 16] abs_K1_6=[3, 6, 9, 12, 15, 18] col_K1_4=[1, 3, 5, 7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547806](https://doi.org/10.5281/zenodo.25547806) |
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25288424](https://doi.org/10.5281/zenodo.25288424) |

## Cite

```bibtex
@misc{jung25288423,
  author = {Jung, Henry Chan},
  title = {Sharp derivative-span bounds and lossless Holevo compression for multi-component optical aperture synthesis},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25547806}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
