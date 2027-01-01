# Non-Uniform Redundant Scaling, Decoupled Lower-Bound Collapse, and Separable Gap Inflation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25426476](https://doi.org/10.5281/zenodo.25426476) · [All versions: 10.5281/zenodo.25426474](https://doi.org/10.5281/zenodo.25426474) · [Zenodo record](https://zenodo.org/records/25426476)

**Keywords:** numerical semigroup, Apery set, Frobenius number, coordinate-envelope gap, non-uniform scaling, coin problem, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, separable gap inflation

## Abstract

Earlier results established that adjoining a single uniform redundant block qm_(I)G₀, or a uniform family q₀m_(I)G₀, …, q_(r − 1)m_(I)G₀, preserves the Apéry set Ap (S; x), Frobenius number F(S), and optimal coordinate-envelope weight M_(env)^(*)(S; x), while collapsing base lower bounds through a shared coin-problem residual ρ_(Q). Here we remove the uniformity restriction entirely: each base generator m_(I)g_(j) (0 ≤ j ≤ m − 1) may carry its own finite tuple of redundant multipliers Q_(j) = (q_(j, 0), …, q_(j, r_(j) − 1)) with r_(j) ≥ 0 (allowing Q_(j) = ∅) and q_(j, k) ≥ 2. We prove that the semigroup S, Apéry set, Frobenius number, and optimal envelope M_(env)^(*) remain identically invariant under a decoupled weight-preserving projection. Furthermore, the lower-bound collapse completely decouples across coordinates: lb_(S)(m_(I)g_(j)) = max_(w ∈ Ap (S₀; x))min_(c ∈ R_(S₀)(w))ρ_(Q_(j))(c_(j)) and lb_(S)(q_(j, k)m_(I)g_(j)) = 0. Consequently, the total gap inflation decomposes as an exact additive sum over coordinates, unscaled coordinates (r_(j) = 0) suffer identically zero deficit, and each coprime family Q_(j) imposes its own Frobenius ceiling F(T_(Q_(j))). All claims are verified across seven pure-integer dual-mode suites.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| non-uniform-redundant-scaling-decoupled-lower-reproduction-1.0.0.zip |  | `309412e99339418a170312db0d743a70b1202be767f7784ed83ec40cac546b4b` | [Zenodo](https://zenodo.org/records/25426476/files/non-uniform-redundant-scaling-decoupled-lower-reproduction-1.0.0.zip?download=1) |
| Jung_2026_non-uniform-redundant-scaling-decoupled-lower.pdf |  | `5d425039b8465d4accfb05ded74bed3de434534c523fe83daf3408a57a1090ab` | [Zenodo](https://zenodo.org/records/25426476/files/Jung_2026_non-uniform-redundant-scaling-decoupled-lower.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq47.py` (-ISB, -ISBO): `SUMMARY: passed=7 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25426476](https://doi.org/10.5281/zenodo.25426476) |

## Cite

```bibtex
@misc{jung25426474,
  author = {Jung, Henry Chan},
  title = {Non-Uniform Redundant Scaling, Decoupled Lower-Bound Collapse, and Separable Gap Inflation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25426476}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
