# Divisibility-Tower Collapse, Dead-Block Filters, and Partial-Factor Obstructions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25423967](https://doi.org/10.5281/zenodo.25423967) · [All versions: 10.5281/zenodo.25423966](https://doi.org/10.5281/zenodo.25423966) · [Zenodo record](https://zenodo.org/records/25423967)

**Keywords:** numerical semigroup, Apery set, Frobenius number, coordinate-envelope gap, divisibility tower, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, dead-block filter

## Abstract

Under iterated product-grid decoupling B_(t + 1) = B_(t) ⋅ {x_(t), y_(t)}, the depth-d Apéry set, Frobenius number, and coordinate-envelope gap split additively along a spine of branch semigroups C_(t) = ⟨x_(t), B_(t)⟩. Previously, all branch invariants were shown to collapse to scalar multiples of C₀ = ⟨x, B₀⟩ when x_(t) ≡ x is constant. We determine the exact reach of this collapse when the multipliers x_(t) vary. Unfolding B_(t) indexes its m ⋅ 2^(t) labelled generators by subsets I ⊆ {0, …, t − 1} with multipliers m_(I) = (∏_(j ∈ I)x_(j))(∏_(j ∉ I)y_(j)). We prove that block I receives coefficient 0 in every pivot-free minimal representation of Ap (C_(t); x_(t)) whenever x_(t) ∣ m_(I). When gcd (x_(t), y_(j)) = 1 for all j < t, these dead blocks form an upward-closed filter in the Boolean lattice characterized by v_(p)(x_(t)) ≤ ∑_(j ∈ I)v_(p)(x_(j)) for every prime p ∣ x_(t). This yields two sharp consequences: (i) multi-step synergistic pruning, where a union block dies even though no proper sub-block does (e.g., x₀ = 6, x₁ = 10, x₂ = 4), and (ii) divisibility-tower full collapse, extending constant-x collapse to every downward divisor chain x_(d − 1) ∣ … ∣ x₀ with gcd (x_(t), y_(j)) = 1 (j < t). Conversely, an explicit witness with x₀ = 6, y₀ = 11, x₁ = 4 (gcd (6, 4) = 2) shows that a proper common factor strictly lowers the true Apéry maximum below naive scaling, obstructing full collapse. All claims are verified by a pure-integer dual-mode script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| divisibility-tower-collapse-dead-block-filters-reproduction-1.0.0.zip |  | `38af280d97882fbe6f177282e1e90a97869659e30a2d2f84097d91b3c5b394f3` | [Zenodo](https://zenodo.org/records/25423967/files/divisibility-tower-collapse-dead-block-filters-reproduction-1.0.0.zip?download=1) |
| Jung_2026_divisibility-tower-collapse-dead-block-filters.pdf |  | `c47e3eead933c5583c61f99b3a6ef52b1bba1b794ee591a1375a8f0f5f463953` | [Zenodo](https://zenodo.org/records/25423967/files/Jung_2026_divisibility-tower-collapse-dead-block-filters.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq44.py` (-ISB, -ISBO): `SUMMARY PASSED=5 FAILED=0 COLLAPSE_CHECKS=2 PRUNING_CHECKS=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25423967](https://doi.org/10.5281/zenodo.25423967) |

## Cite

```bibtex
@misc{jung25423966,
  author = {Jung, Henry Chan},
  title = {Divisibility-Tower Collapse, Dead-Block Filters, and Partial-Factor Obstructions},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25423967}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
