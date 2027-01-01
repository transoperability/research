# Chain-termination rigidity and weighted Tanaka prolongation for asymmetric two-chain rational-curve bracket tables

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25602048](https://doi.org/10.5281/zenodo.25602048) · [All versions: 10.5281/zenodo.25289582](https://doi.org/10.5281/zenodo.25289582) · [Zenodo record](https://zenodo.org/records/25602048)

**Keywords:** rational curves, asymmetric splitting, Tanaka prolongation, graded Lie algebra, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Equal-length two-chain rational-curve bracket tables (a, a, 0) (a ≥ 2) admit cross-chain Jacobi completions under the parity–symmetry law σ = (−1)^(a − 1). Relaxing the equal-length assumption to asymmetric splittings (a₁, a₂, 0) with 2 ≤ a₁ < a₂, we study the prolongation relative to the subalgebra 𝔤₀ ⊂ 𝔡𝔢𝔯₀(𝔪) of degree-0 derivations preserving the splitting 𝔪₋₁ = E ⊕ V. Three sharp structural changes emerge. First, cross-chain terminal couplings are strictly rigid to equal lengths: neither the long-chain coupling [v₁, c_(2, a₂)] = w nor the short-chain coupling [v₂, c_(1, a₁)] = w can be completed to satisfy the Jacobi identity for any a₁ < a₂, because the shorter chain terminates at [e, c_(1, a₁)] = 0 and forces a vanishing contradiction. Second, self-terminal couplings [v_(i), c_(i, a_(i))] = w_(i) (i = 1, 2) are Jacobi-completable if and only if each coupled a_(i) ≥ 3 is odd. If the short chain is coupled (alone or together with the long one), D|_(V) is forced to be diagonal, dim 𝔤₀ = 3, and dim 𝔤₁ = 1, spanned by a weighted prolongation φ_(e)^(asym) with α_(e) = −2 and M_(e) = diag (a₁, a₂). If only the long chain is coupled, the shear T: v₂ ↦ v₁, c_(2, k) ↦ c_(1, k) (1 ≤ k ≤ a₁), zero on all other basis vectors, survives in 𝔤₀, so dim 𝔤₀ = 4; and besides φ_(e)^(asym) there is ψ ∈ 𝔤₁ with ψ(e) = T, ψ(c_(2, k)) = k c_(1, k − 1) (1 ≤ k ≤ a₁ + 1, c_(1, 0):= v₁), zero elsewhere, so dim 𝔤₁ ≥ 2 (equal to 2 in all 6 long-only cases in the replay verifier, and also for (2, 7), (4, 7), (3, 9)). By contrast, under the unrestricted classical Tanaka definition 𝔤₀^(std) = 𝔡𝔢𝔯₀(𝔪), uncoupled directions admit additional derivations De = v₂ (short-only) or De = v₁ (long-only), raising (3, 5) dimensions from (3, 1) to (4, 3) (short-only) and from (4, 2) to (5, 5) (long-only), while dual coupling agrees at (3, 1). All analytical claims are proved in full and verified in exact rational arithmetic over 28 asymmetric test cases.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_asymmetric-chain-prolongation.pdf](Jung_2026_asymmetric-chain-prolongation.pdf) | 114,235 | `8903a652c483f406988545d1f568e3f753795f2989b599914b85b12ddfb10a24` | [Zenodo](https://zenodo.org/records/25602048/files/Jung_2026_asymmetric-chain-prolongation.pdf?download=1) |
| asymmetric-chain-prolongation-reproduction-1.0.3.zip | 125,718 | `98ac174bfd1f8860a4c07efe2df81c06ca641520a8f96d3ada67ea96a5d1eb02` | [Zenodo](https://zenodo.org/records/25602048/files/asymmetric-chain-prolongation-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_asymmetric_chains.py` (-ISB, -ISBO): `ASYM_CHAINS_VERIFIED cross_long=5 cross_short=5 self_short_dual=7 self_long=6 self_even_fail=5 phi_e=13 shear_psi=6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25602048](https://doi.org/10.5281/zenodo.25602048) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25548210](https://doi.org/10.5281/zenodo.25548210) |
| 1.0.1 | 2026-12-17 | [10.5281/zenodo.25321290](https://doi.org/10.5281/zenodo.25321290) |
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25289583](https://doi.org/10.5281/zenodo.25289583) |

## Cite

```bibtex
@misc{jung25289582,
  author = {Jung, Henry Chan},
  title = {Chain-termination rigidity and weighted Tanaka prolongation for asymmetric two-chain rational-curve bracket tables},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602048}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
