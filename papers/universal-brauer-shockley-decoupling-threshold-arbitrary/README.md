# Universal Brauer-Shockley Decoupling Threshold for Arbitrary Product Grids B x (x, y)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25422408](https://doi.org/10.5281/zenodo.25422408) · [All versions: 10.5281/zenodo.25422407](https://doi.org/10.5281/zenodo.25422407) · [Zenodo record](https://zenodo.org/records/25422408)

**Keywords:** Frobenius problem, Apery set, Brauer-Shockley identity, optimality gap, product grids, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, Brauer--Shockley identity

## Abstract

In multi-representation Apéry envelope minimization for a numerical semigroup S = ⟨a₀, …, a_(k − 1)⟩ with fixed pivot p ∈ {0, …, k − 1}, the forced coordinatewise lower bound satisfies M_(lb)^((p)) ≤ M_(env)^((p, *)) with optimality gap gap^((p)) = M_(env)^((p, *)) − M_(lb)^((p)) ≥ 0. Earlier work established a representation-preserving bijection for two-generator product grids {u, v} × {x, y} above the sharp threshold y ≥ (u − 1)v + 1, where the x-layer contributed zero gap because two-generator Apéry elements are uniquely represented. Here we lift this theorem to arbitrary m-generator numerical semigroups B = ⟨b₀, …, b_(m − 1)⟩ (m ≥ 2) with pivot b₀ = u and Frobenius number F(B). Using the Brauer–Shockley identity M_(B) = max Ap(B; u) = F(B) + u, we prove that whenever y ≥ F(B) + u + 1, the map Φ(w₀, z) = w₀x + yz is a bijection from Ap(B; u) × Ap(⟨x, B⟩; x) onto Ap(B ⋅ {x, y}; ux) whose representation set splits as the exact Cartesian product ℛ_(B)^(Ap)(w₀) × ℛ_(B)(z). This yields the universal additive gap law gap⁽⁰⁾(B ⋅ {x, y}; ux) = x ⋅ gap(B; u) + y ⋅ gap(⟨x, B⟩; x), in which both terms are genuinely active for m ≥ 3 (illustrated by B = ⟨4, 6, 9⟩, u = 9, x = 10, y = 21, where 144 = 10 ⋅ 6 + 21 ⋅ 4). We prove sharpness of representation preservation right at y = F(B) + u via the exact cross-layer collision M_(B)x = xy. A strict pure-integer dual-mode verifier checks 28 universal bijections across seven 3- and 4-generator semigroups, the doubly active 144 identity, and 5 exact cross-layer collisions with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_universal-brauer-shockley-decoupling-threshold-arbitrary.pdf](Jung_2026_universal-brauer-shockley-decoupling-threshold-arbitrary.pdf) | 141,823 | `f759449040444512c8062d39f46d003befa26226ff0977fe55a04b356f0f2ed5` | [Zenodo](https://zenodo.org/records/25422408/files/Jung_2026_universal-brauer-shockley-decoupling-threshold-arbitrary.pdf?download=1) |
| universal-brauer-shockley-decoupling-threshold-arbitrary-reproduction-1.0.0.zip | 147,826 | `1a4ce39ab85f9f9ccc1be31d85b4dcbc6e1e47a331838af1ba9b0deaf38d8496` | [Zenodo](https://zenodo.org/records/25422408/files/universal-brauer-shockley-decoupling-threshold-arbitrary-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq42.py` (-ISB, -ISBO): `SUMMARY PASSED=5 FAILED=0 BIJ_CHECKS=28 COLL_CHECKS=5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25422408](https://doi.org/10.5281/zenodo.25422408) |

## Cite

```bibtex
@misc{jung25422407,
  author = {Jung, Henry Chan},
  title = {Universal Brauer-Shockley Decoupling Threshold for Arbitrary Product Grids B x (x, y)},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25422408}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
