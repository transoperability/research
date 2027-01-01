# Exact Minimax Error of the Coordinate-Wise Trimmed Mean under Variance Resilience

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25831474](https://doi.org/10.5281/zenodo.25831474) · [All versions: 10.5281/zenodo.25822359](https://doi.org/10.5281/zenodo.25822359) · [Zenodo record](https://zenodo.org/records/25831474)

**Keywords:** Byzantine-robust aggregation, trimmed mean, differential privacy, minimax lower bound, Huber contamination, formal verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under empirical variance resilience (Var(r|_(H)) ≤ σ² for an honest subset H ⊆ [n] with |H| = m ≥ n − f and 0 ≤ f < n/2), we prove that the coordinate-wise f-trimmed mean attains the exact finite-sample Euclidean minimax error σ√(f/(n-2f)) across all dimensions d ≥ 1 (refining to σ√(f/(m-f)) for larger honest subsets), closing the factor-of-4 gap in Sharma, Parewa, and Kumar (arXiv:2612.45690v1). We further show that any two admissible honest subsets have mean distance at most 2σ√(f/(n-2f)), double the joint central ε-differentially private and Byzantine floor via a symmetric three-block witness for 2f + k < n and e^(kε)(1 − p) < p, establish persistent T-independent multi-round adaptive first-order optimization floors, and prove a non-asymptotic Huber ϵ-contamination Gaussian location floor for 0 < ϵ < 1/2. All finite-sample algebraic certificates are checked with exact integer arithmetic in verify_byzantine_minimax.py.

Open question. Noisy trimmed-mean constant under joint central DP. Against the doubled floor min((f+k)R/(n-f), σ√((f+k)/(n-2f-k)))≤ s of Theorem (in the paper), what is the exact finite-sample constant ratio achieved by a calibrated differentially private clipped trimmed mean across (n, f, ε, σ, R, p)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-minimax-error-coordinate-wise-trimmed.pdf |  | `6a4dbbdce78e3c474b394e2629c7786f65b9e8e0fc002c8b53c8721e8849d7e0` | [Zenodo](https://zenodo.org/records/25831474/files/Jung_2026_exact-minimax-error-coordinate-wise-trimmed.pdf?download=1) |
| exact-minimax-error-coordinate-wise-trimmed-reproduction-1.0.1.zip |  | `ff19d0c90dbb88be34337ed5591bc04460e5a2db3a4f814467a9cdd7d0be18eb` | [Zenodo](https://zenodo.org/records/25831474/files/exact-minimax-error-coordinate-wise-trimmed-reproduction-1.0.1.zip?download=1) |

## Machine check before release

- `verify_byzantine_minimax.py` (-ISB, -ISBO): `VERDICT=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25831474](https://doi.org/10.5281/zenodo.25831474) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25822360](https://doi.org/10.5281/zenodo.25822360) |

## Cite

```bibtex
@misc{jung25822359,
  author = {Jung, Henry Chan},
  title = {Exact Minimax Error of the Coordinate-Wise Trimmed Mean under Variance Resilience},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25831474}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
