# Universal Asymptotic Gap Theorem and Product-Grid Factorization for Arbitrary Coprime Pairs (a, b) x (r, s)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25603665](https://doi.org/10.5281/zenodo.25603665) · [All versions: 10.5281/zenodo.25418795](https://doi.org/10.5281/zenodo.25418795) · [Zenodo record](https://zenodo.org/records/25603665)

**Keywords:** Frobenius problem, Apery set, Sylvester duality, optimality gap, product grid, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

For a numerical semigroup S = ⟨a₀, …, a_(k − 1)⟩ with gcd (a₀, …, a_(k − 1)) = 1 and fixed pivot p ∈ {0, …, k − 1}, the forced coordinatewise lower bound M_(lb)^((p)) = ∑_(j ≠ p)(max_(0 ≤ r < a_(p))min_(c ∈ ℛ_(p)(r))c_(j))a_(j) never exceeds the exact Apéry envelope optimum M_(env)^((p, *)). Extending the {2, 3} × {r, s} factorization from our preceding work, we prove a universal asymptotic gap theorem for arbitrary coprime pairs 2 ≤ a < b with Frobenius number F = ab − a − b. First, for every integer x ≥ 2ab − a − b + 1, the semigroup ⟨x, a, b⟩ at pivot p = 0 (a₀ = x) satisfies m^(lb) = (0, b − 1, a − 1), M_(lb)⁽⁰⁾ = 2ab − a − b = ab + F, M_(env)^((0, *)) = x + F, and gap_(a, b)(x) = x − ab, with every representation (δ_(a), δ_(b)) ∈ ℤ_(≥ 0)² of x − ab = δ_(a)a + δ_(b)b generating an optimal covering box [0, b − 1 + δ_(a)] × [0, a − 1 + δ_(b)]. Second, on the entire half-line x ≥ ab, the gap vanishes if and only if x = ab. Third, the general product grid {a, b} × {r, s} with gcd (r, s) = 1 and r, s ≥ ab satisfies M_(lb)(ur) = (u − 1)vr + (2ab − a − b)s and gap(ur) = s gap_(a, b)(r) for u ∈ {a, b}, v = a + b − u (symmetrically for us). A pure-integer dual-mode verifier checks 30 assertions across six coprime base pairs and three higher-order product grids with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-asymptotic-gap-theorem-product-grid.pdf |  | `d8325f254df8bdb0120ebf75c2c996404b278360f918d374679207dd3f757d82` | [Zenodo](https://zenodo.org/records/25603665/files/Jung_2026_universal-asymptotic-gap-theorem-product-grid.pdf?download=1) |
| universal-asymptotic-gap-theorem-product-grid-reproduction-1.0.3.zip |  | `ca20a3a7d9f1fe38dc70cd72136389c9bd68191b6480f5cd1dbca693ad6b1c54` | [Zenodo](https://zenodo.org/records/25603665/files/universal-asymptotic-gap-theorem-product-grid-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq38.py` (-ISB, -ISBO): `SUMMARY PASSED=30 FAILED=0 THM1_CHECKS=12 THM2_CHECKS=6 GRID_CHECKS=12`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25603665](https://doi.org/10.5281/zenodo.25603665) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553394](https://doi.org/10.5281/zenodo.25553394) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25498174](https://doi.org/10.5281/zenodo.25498174) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25418796](https://doi.org/10.5281/zenodo.25418796) |

## Cite

```bibtex
@misc{jung25418795,
  author = {Jung, Henry Chan},
  title = {Universal Asymptotic Gap Theorem and Product-Grid Factorization for Arbitrary Coprime Pairs (a, b) x (r, s)},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25603665}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
