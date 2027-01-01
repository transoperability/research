# Three-Regime Werner Bounds and Pure-State Dichotomy for Conditional Entanglement of Mutual Information

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25817345](https://doi.org/10.5281/zenodo.25817345) · [All versions: 10.5281/zenodo.25807485](https://doi.org/10.5281/zenodo.25807485) · [Zenodo record](https://zenodo.org/records/25817345)

**Keywords:** conditional entanglement of mutual information, Werner states, isotropic states, two-copy norm, dimension-independent faithfulness, pure-state effects, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Yang (Conditional Entanglement of Mutual Information is Dimension-Independent Faithful, arXiv:2612.41308v1) proves E_(I)(ρ) ≥ Tr (ρlog₂X) − log₂g(X) (X > 0) for conditional entanglement of mutual information, determines E_(I)(W_(p)) on Werner states for p ≥ p_(d), and leaves open the exact value of E_(I)(W_(p)) on (1/2, p_(d)) and the sharpness of the logarithmic test bound on further families. We establish four exact results around those boundaries. First, we compute the exact supremum Φ_(d)(p) of Yang’s logarithmic bound over U ⊗ U-invariant tests X = P₊ + zP₋ for all d ≥ 2 and p ∈ [1/2, 1], obtaining a three-regime C¹ bitangent curve for d ≥ 3 and doubling both Yang’s lower bound on [1/2, p_(kink)] and the fixed-d near-boundary scaling coefficient relative to the opposite order of limits. Second, combining the bound E_(I) ≤ E_(F) of Yang, Horodecki and Wang with Vollbrecht–Werner’s entanglement of formation and convexity against Yang’s universal trivial-extension upper bound, we certify strict suboptimality of the trivial extension on qubits past u₂ = 3/4 through p = 21/25, and strictly improve the tangent upper bound at d = 3, p = 25/41. Third, we evaluate the exact two-copy norm for isotropic tests, giving E_(I)(ρ) ≥ D_(bin)⁺(F∥1/d) and doubling the fixed-effect corollary bound across (1/d, 1]. Fourth, for every rank-1 pure-state effect M = |ψ⟩⟨ψ| with largest Schmidt eigenvalue λ₁, we prove g(M) = h(M) = λ₁ and E_(I)(ρ) ≥ D_(bin)⁺(F∥λ₁) for F ≥ λ₁, contrasted with the antisymmetric projector P₋, where g(P₋) = h(P₋) holds if and only if d = 2. All finite exact-rational witnesses are reproduced by a standalone standard-library Python verifier.

Open question. (1) Continuing Yang’s Section 9 Question (1): at d = 2 (where p₂ = 1), does there exist a finite-dimensional extension beating (1)/(2)D_bin(p|1/4) for all p ∈ (1/2, 1), or is there a sharp threshold p₂^(*) ∈ (21/25, 1)? (A numerical common tangent suggests that such a threshold is at least about 0.875.) (2) Continuing Yang’s Section 9 Question (2): equality in Eq. (in the paper) on a mixed family already occurs for full-rank effects, since for d ≥ 3 and p ∈ [p_(d), 1) the effect (P₊ + … Start here. Run python3 -I -B verify_cemi_faithfulness.py to reproduce all certified checks, then test explicit two-qubit classical-quantum flag extensions above p = 21/25.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_three-regime-werner-bounds-pure-state.pdf |  | `c6a8e7e04323256f696bfc6d275fa36edf8b215ef9c29b1d0eb97b16a8edc315` | [Zenodo](https://zenodo.org/records/25817345/files/Jung_2026_three-regime-werner-bounds-pure-state.pdf?download=1) |
| three-regime-werner-bounds-pure-state-reproduction-1.0.2.zip |  | `e36c0be2cf477e59dcb3a7a609a69b21b776e110d9392739be230fda53434015` | [Zenodo](https://zenodo.org/records/25817345/files/three-regime-werner-bounds-pure-state-reproduction-1.0.2.zip?download=1) |

## Machine check before release

- `verify_cemi_faithfulness.py` (-ISB, -ISBO): `CEMI_FAITHFULNESS_VERIFICATION_STATUS PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25817345](https://doi.org/10.5281/zenodo.25817345) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25816899](https://doi.org/10.5281/zenodo.25816899) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25807486](https://doi.org/10.5281/zenodo.25807486) |

## Cite

```bibtex
@misc{jung25807485,
  author = {Jung, Henry Chan},
  title = {Three-Regime Werner Bounds and Pure-State Dichotomy for Conditional Entanglement of Mutual Information},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25817345}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
