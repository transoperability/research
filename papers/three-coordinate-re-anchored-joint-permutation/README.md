# Three-Coordinate Re-Anchored Joint Permutation Absorption and Exact Burning-Number Convergence

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25843081](https://doi.org/10.5281/zenodo.25843081) · [All versions: 10.5281/zenodo.25623596](https://doi.org/10.5281/zenodo.25623596) · [Zenodo record](https://zenodo.org/records/25843081)

**Keywords:** weighted graph burning, absorption hierarchy, threshold convergence, re-anchoring, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Multi-re-anchored joint permutation ambient absorption M_(π)^((q))(k) replaces up to q coordinates of 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)) with external vertices prior to optimizing over S_(c_(r) + k). We advance this hierarchy to the three-coordinate tier M_(π)⁽³⁾(k) and record the exact burning-number threshold: at full budget q = c_(r) + k the anchor disappears, ℛ_(c_(r) + k)(𝒜(k)) = V^(c_(r) + k), and M_(π)^((c_(r) + k))(k) = 0 if and only if b_(w)(G) ≤ c_(r) + k by unfolding the definitions. We prove bi-monotonicity in (k, q), soundness b_(w)(G) ≤ c_(r) + min_(k ≥ 0)(k + M_(π)^((q))(k)), a finite-budget exact convergence corollary (c_(r) + τ_((q))^(*) = b_(w)(G) whenever b_(w)(G) ≥ c_(r) and q ≥ b_(w)(G); this is saturation of the anchor, not an algorithm—evaluating M_(π)^((q))(k) at full budget is the burning decision itself), and a ten-level pointwise dominance chain. Bitmask-accelerated pure-integer dual-solver verification constructs a 37-vertex edge-weighted graph G₁ witnessing simultaneous ten-level separation (10 < 12 < 16 < 21 < 25 < 26 < 29 < 30 < 31 < 32) and a 10-vertex witness W₂ where three-coordinate re-anchoring closes the gap from M_(π)⁽²⁾(1) = 1 to M_(π)⁽³⁾(1) = 0 and achieves exact tightness b_(w)(W₂) = 3.

Open question. What is the minimum number of vertices needed for simultaneous ten-level strict separation, and for an analogous separation extending to q = 4?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| three-coordinate-re-anchored-joint-permutation-reproduction-1.0.2.zip |  | `4d094546eb833bdcb08815a124cd4f1ab8d03f19c139ca318e3a04ddedf019bc` | [Zenodo](https://zenodo.org/records/25843081/files/three-coordinate-re-anchored-joint-permutation-reproduction-1.0.2.zip?download=1) |
| Jung_2026_three-coordinate-re-anchored-joint-permutation.pdf |  | `717ef2a46d3e79ad1b96475794edc113929cc3a6c143ae3cc6a684d54a3439d0` | [Zenodo](https://zenodo.org/records/25843081/files/Jung_2026_three-coordinate-re-anchored-joint-permutation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25843081](https://doi.org/10.5281/zenodo.25843081) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25827138](https://doi.org/10.5281/zenodo.25827138) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623597](https://doi.org/10.5281/zenodo.25623597) |

## Cite

```bibtex
@misc{jung25623596,
  author = {Jung, Henry Chan},
  title = {Three-Coordinate Re-Anchored Joint Permutation Absorption and Exact Burning-Number Convergence},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25843081}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
