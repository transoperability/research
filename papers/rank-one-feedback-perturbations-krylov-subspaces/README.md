# Rank-One Feedback Perturbations of Krylov Subspaces: Exact Horner-Moment Annihilator Shift and Quotient Factorization

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25844832](https://doi.org/10.5281/zenodo.25844832) · [All versions: 10.5281/zenodo.25844831](https://doi.org/10.5281/zenodo.25844831) · [Zenodo record](https://zenodo.org/records/25844832)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, Krylov subspace, rank-one perturbation, minimal annihilator, Horner polynomial

## Abstract

We extend SELF-24898140 (Concept DOI 10.5281/zenodo.24898140; baseline v1.0.1 10.5281/zenodo.24984547) and SELF-24898140-H1 by relaxing upper-triangularity to an arbitrary rank-one feedback perturbation T = T₀ + uw^(T) ∈ M_(n)(F) over a field F (u, w ∈ F^(n)). We prove three exact structural results. First, the baseline Krylov subspace 𝒦₀:= 𝒦(T₀, u) is T-invariant and satisfies 𝒦(T, u) = 𝒦(T₀, u) as subspaces. Second, if p_T_0,u(x) = ∑_j=0^d c_j x^j (c_(d) = 1) is the unperturbed minimal annihilator of u, then the perturbed minimal annihilator obeys the closed-form Horner-moment shift law p_T,u(x) = p_T_0,u(x) - ∑_k=0^d-1 μ_k H_k(x), where μ_(k):= w^(T)T₀^(k)u and H_k(x):= ∑_j=k+1^d c_j x^j-k-1; in particular, if w ⟂ 𝒦(T₀, u), the perturbation is Krylov-invisible (p_(T, u) = p_(T₀, u)). Third, for any arbitrary seed v ∈ F^(n), T induces a block upper-triangular decomposition relative to 𝒦₀ and F^(n)/𝒦₀, yielding the exact factorization p_T,v(x) = p_T_0, v(x) · p_T|_K_0, v(x) with v = p_T_0, v(T)v ∈ K_0. All theorems and negative controls are verified over 𝔽₂ and 𝔽₃ via pure-integer exact arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| rank-one-feedback-perturbations-krylov-subspaces-reproduction-1.0.0.zip |  | `3a7dff44b83666dc6109aa8a3a8c03a79a5cc398de9e4681a11aa7fffd4b9996` | [Zenodo](https://zenodo.org/records/25844832/files/rank-one-feedback-perturbations-krylov-subspaces-reproduction-1.0.0.zip?download=1) |
| Jung_2026_rank-one-feedback-perturbations-krylov-subspaces.pdf |  | `7f09d8e74b66f6cbfec24e7d188d9b55845d12e39dbdedb2e7b25099b5340091` | [Zenodo](https://zenodo.org/records/25844832/files/Jung_2026_rank-one-feedback-perturbations-krylov-subspaces.pdf?download=1) |

## Machine check before release

- `verify_rank1_krylov_shift_20261215.py` (-ISB, -ISBO): `SUMMARY: 6/6 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25844832](https://doi.org/10.5281/zenodo.25844832) |

## Cite

```bibtex
@misc{jung25844831,
  author = {Jung, Henry Chan},
  title = {Rank-One Feedback Perturbations of Krylov Subspaces: Exact Horner-Moment Annihilator Shift and Quotient Factorization},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25844832}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
