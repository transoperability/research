# Redundant-Block Gap Inflation and Envelope Invariance in Residual Product Grids

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25603766](https://doi.org/10.5281/zenodo.25603766) · [All versions: 10.5281/zenodo.25424835](https://doi.org/10.5281/zenodo.25424835) · [Zenodo record](https://zenodo.org/records/25603766)

**Keywords:** numerical semigroup, Apery set, Frobenius number, coordinate-envelope gap, redundant block, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, envelope invariance

## Abstract

In the dead-block lattice of an iterated product grid, surviving residual branch semigroups take the multi-block form ⟨x_(t), ⋃_(I ∈ ℒ_(t))m_(I)G₀⟩. A natural reduction removes any live block J ∈ ℒ_(t) whose multiplier is an integer multiple m_(J) = qm_(I) (q ≥ 2) of another live block I ∈ ℒ_(t). We prove that this reduction creates a sharp dichotomy between invariant and presentation-sensitive quantities. Specifically, augmenting S₀ = ⟨x, m_(I)G₀⟩ by the redundant scaled block qm_(I)G₀ leaves the semigroup S, the Apéry set Ap (S; x), the maximum M_(S)(x), the Frobenius number F(S), and the optimal coordinate-envelope bound M_(env)^(*)(S; x) identically unchanged. However, because every q copies of a base generator m_(I)g can be traded for one copy of qm_(I)g at identical weight, the componentwise lower bound drops according to the exact modulo-q formula lb_(S)(m_(I)g) = max_(w ∈ Ap (S₀; x))min_(c ∈ R_(S₀)(w))(c_(g) mod q) with lb_(S)(qm_(I)g) = 0. Consequently, the coordinate-envelope gap inflates by the exact deficit M_(lb)(S₀; x) − M_(lb)(S; x) ≥ 0, which vanishes when q > max_(g)lb_(S₀)(m_(I)g) and is strictly positive otherwise. All identities are verified by a pure-integer dual-mode script across five suites.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_redundant-block-gap-inflation-envelope-invariance.pdf |  | `584bf73aaded3f9cebca2bfaad09aba80bca5d974e94a45d7b2700550cd2475d` | [Zenodo](https://zenodo.org/records/25603766/files/Jung_2026_redundant-block-gap-inflation-envelope-invariance.pdf?download=1) |
| redundant-block-gap-inflation-envelope-invariance-reproduction-1.0.3.zip |  | `ac702d6d41c07f3a198ca6fd32ab960e04572d5c8c3b74fbec47d3aeb92a2378` | [Zenodo](https://zenodo.org/records/25603766/files/redundant-block-gap-inflation-envelope-invariance-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq45.py` (-ISB, -ISBO): `SUMMARY PASSED=5 FAILED=0 INVARIANCE_CHECKS=4 INFLATION_CHECKS=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25603766](https://doi.org/10.5281/zenodo.25603766) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553474](https://doi.org/10.5281/zenodo.25553474) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25493471](https://doi.org/10.5281/zenodo.25493471) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25424836](https://doi.org/10.5281/zenodo.25424836) |

## Cite

```bibtex
@misc{jung25424835,
  author = {Jung, Henry Chan},
  title = {Redundant-Block Gap Inflation and Envelope Invariance in Residual Product Grids},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25603766}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
