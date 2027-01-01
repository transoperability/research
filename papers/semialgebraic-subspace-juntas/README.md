# Local-Shattering Lower Bounds for Semi-Algebraic Subspace Juntas: Tightness Up to O(log(t(ℓ+1))) for Degree ℓ ≥ 2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25609881](https://doi.org/10.5281/zenodo.25609881) · [All versions: 10.5281/zenodo.25585798](https://doi.org/10.5281/zenodo.25585798) · [Zenodo record](https://zenodo.org/records/25609881)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, local-shattering lower bounds, semi-algebraic subspace juntas, tightness

## Abstract

Aaronson, Lee, and Li (arXiv:2603.07388v3, Theorem 8, p. 11) proved that the class ℱ_(n, ℓ, k, t)^(b) of b-combinations of t degree- ≤ ℓ polynomials evaluated on a k-dimensional projection of ℝ^(n) has VC-dimension at most 2(kn + tC(k + ℓ, ℓ))log₂(12t(ℓ + 1)), while giving only a lower bound of n and asking in §7 (p. 14) for a tighter bound, a matching lower bound, and optimal k-dependence. Using the local-shattering method of Erlich, Chazan, Petrack, and Levy (1997), we prove that for all n ≥ k ≥ 2, ℓ ≥ 2, t ≥ 1, and any Boolean combiner b with a vertex sensitive to all t coordinates, VCdim(ℱ_(n, ℓ, k, t)^(b)) ≥ k(n − k) + t (C(k + ℓ, ℓ) − 1), along with corresponding k = 1, ℓ ≥ 2 bounds. Since C(k + ℓ, ℓ) ≥ 6 for k, ℓ ≥ 2, the upper-bound parameter count exceeds the lower bound by a factor at most 6/5; thus for ℓ ≥ 2 and any Boolean combiner b admitting a vertex sensitive to all t coordinates, Theorem 8 of arXiv:2603.07388v3 is tight up to universal constants and the O(log (t(ℓ + 1))) factor. We also note the constant-factor Grassmannian tightening kn → k(n − k) in the upper bound (analytically < 3; at most 235/91 for n ≤ 12), and record the classical Θ(ntlog t) regime for linear degree (ℓ = 1, b ∈ {AND_(t), OR_(t)}, 2 ≤ t ≤ k, n ≥ 4).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| semialgebraic-subspace-juntas-reproduction-1.0.1.zip |  | `8884227addde5a85c1ea2b2a3723af82a3fc57a9750ba711731a43b313732a74` | [Zenodo](https://zenodo.org/records/25609881/files/semialgebraic-subspace-juntas-reproduction-1.0.1.zip?download=1) |
| Jung_2026_semialgebraic-subspace-juntas.pdf |  | `669fe8bdeeacb86c62715d06729083df827a71e495e9f6c493824c8ea40d370b` | [Zenodo](https://zenodo.org/records/25609881/files/Jung_2026_semialgebraic-subspace-juntas.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `semialgebraic_subspace_juntas.lean`: `'Aaronson260307388.thm16_degree_bound_in_parameters' depends on axioms: [propext, Quot.sound]`
- `verify_semialgebraic_subspace_juntas.c` (-O0, -O3): `SUMMARY|TOTAL=210|FNV1A_64=729ec7cf62942795`
- `check_independent_subspace_juntas.py` (-ISB, -ISBO): `RESULT ALL_PASS`
- `verify_semialgebraic_subspace_juntas.py` (-ISB, -ISBO): `SUMMARY|TOTAL=210|FNV1A_64=729ec7cf62942795`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25609881](https://doi.org/10.5281/zenodo.25609881) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25585799](https://doi.org/10.5281/zenodo.25585799) |

## Cite

```bibtex
@misc{jung25585798,
  author = {Jung, Henry Chan},
  title = {Local-Shattering Lower Bounds for Semi-Algebraic Subspace Juntas: Tightness Up to O(log(t(ℓ+1))) for Degree ℓ ≥ 2},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25609881}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
