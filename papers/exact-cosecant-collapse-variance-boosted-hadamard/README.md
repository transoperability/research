# Exact Cosecant Collapse and Variance-Boosted Hadamard-Norm Bound for Prefix Sums

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25832837](https://doi.org/10.5281/zenodo.25832837) · [All versions: 10.5281/zenodo.25832836](https://doi.org/10.5281/zenodo.25832836) · [Zenodo record](https://zenodo.org/records/25832837)

**Keywords:** Hadamard norm, prefix-sum matrix, differential privacy, factorization norm, B2AGI, Transoperability, Theory of Transoperability, ToT, continual counting

## Abstract

We strengthen the existential strict-improvement theorem of Upadhyay (arXiv:2612.46509v1) for the Hadamard (factorization) norm γ₂(M[n]) of the n × n prefix-sum matrix into explicit, global, non-asymptotic quantitative bounds. First, an exact angle reduction collapses the squared-sine difference formula for the diagonal entries m_(n, i) = |H[n]|_(ii) to a sum of two cosecants bounded below by (2)/(2n+1), yielding the strictly increasing elementary bound Var(m_n)≥(n^2-1)/(3(2n+1)^2)≥(1)/(25) for all n ≥ 2 and the continuum limit _n→∞Var(m_n)=(1)/(4). Second, Haagerup’s Schur-multiplier characterization applied to the polar factor yields the exact rectangular lower bound γ_2(H)≥(n)/(m)[((1)/(n)|H|_S_1)^2+Var(diag((HH^)^1/2))], which simplifies with unit prefactor for square matrices and immediately produces an explicit zero-ϵ strict improvement over the uniform witness for every n ≥ 2, with asymptotic gain at least (π)/(8 n)-O(^-2n). Third, the orthogonal sign kernel gives an explicit positive step interval for Upadhyay’s perturbation family and identifies the canonical diagonal witness g(i) ∝ m_(n, i) as the unique unit-norm maximizer of the first variation. Fourth, we certify the exact primal-dual optimum γ_2(M[2])=2/√(3) together with a five-level strict radical chain. Fifth, primal semidefinite symmetrization proves P = Q without loss for every symmetric matrix, and numerical evaluations over n ∈ {2, …, 64} observe a maximum gap of 0.076126 at n = 18.

Open question. Second-order constant C^(*). Companion work (arXiv:2612.44794) studies γ_2(M[n])=(1)/(π) n+C^*+o(1). Corollary (in the paper) is compatible both with C^(*) = C_(MNT) (gap decaying as Θ(1/ln n), matching the observed decline over n = 18..64) and with C^(*) > C_(MNT) (gap converging to a positive constant). Determining which holds, and proving monotonicity of Δ_(SDP)(n) for all n > 64, remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-cosecant-collapse-variance-boosted-hadamard.pdf |  | `212b73ce2934d9af4934b0ebabf826da3222ad16e954be0bc23dcfebf11a3838` | [Zenodo](https://zenodo.org/records/25832837/files/Jung_2026_exact-cosecant-collapse-variance-boosted-hadamard.pdf?download=1) |
| exact-cosecant-collapse-variance-boosted-hadamard-reproduction-1.0.0.zip |  | `032ac1a8314f891f4585087287d49e7db7da9c6ee2a6c8b18508316b75b499d8` | [Zenodo](https://zenodo.org/records/25832837/files/exact-cosecant-collapse-variance-boosted-hadamard-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_hadamard_prefix_sum.py` (-ISB, -ISBO): `PASS_ALL=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25832837](https://doi.org/10.5281/zenodo.25832837) |

## Cite

```bibtex
@misc{jung25832836,
  author = {Jung, Henry Chan},
  title = {Exact Cosecant Collapse and Variance-Boosted Hadamard-Norm Bound for Prefix Sums},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25832837}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
