# Exact Closed-Form Plotkin Lower Bound and Explicit Linear-Redundancy Construction for Asymmetric Hamming-Weight Function-Correcting Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25770194](https://doi.org/10.5281/zenodo.25770194) · [All versions: 10.5281/zenodo.25577960](https://doi.org/10.5281/zenodo.25577960) · [Zenodo record](https://zenodo.org/records/25770194)

**Keywords:** function-correcting codes, binary asymmetric channels, Hamming weight, Plotkin bound, Sylvester-Hadamard codes, constant-weight codes, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\endsloppypar

## Abstract

Building on Hareesh K. and B. Sundar Rajan’s asymmetric function-correcting codes (AFCCs) for binary asymmetric channels (arXiv:2612.37558v1), we give new lower and upper bounds of linear order for the Hamming weight function w_(H): 𝔽₂^(k) → {0, …, k} with total error budget t = t₁ + t₀ and T = t + 1. First, we prove an exact closed form for the integer minimization quantity S(M, t) in their refined Plotkin bound for all M ≥ 2 and all t ≥ max (1, M − 2): S(M, t) = ⌊(3M² − 4M + 1)/4⌋(t + 1) − M(M − 1)(M + 1)/6, achieved with equality by a two-cluster weight vector. Optimizing odd M≈√(6(t+1))-1 yields the asymptotic lower bound r_w(k,t_1,t_0)≥ 3t+(11)/(3)-(4√(6))/(3)√(t+1)-(2)/(3(M+1)) whenever M ≤ min (k + 1, t + 1) for an odd integer M ≥ 3 nearest to √(6(t+1))-1 (in particular for k ≥ 2t at t ≥ 6), raising the analytic lower-bound coefficient from 2 to 3 asymptotically (finite-t values appear). Second, whereas establishes Gilbert–Varshamov-type and constant-weight existence upper bounds (and explicit Construction 3 vectors in Example 7 for t = 2, 3, 4, 5 with redundancies r = 5, 7, 10, 12 versus 8, 12, 16, 20 here), applying the constant-weight parity observation of their Construction 2 and Remark 6 to Construction 3 (weight modulo T) with complemented rows of the Sylvester–Hadamard matrix gives a universal explicit, deterministic parity family achieving r_(w)(k, t₁, t₀) ≤ 5t for all t ≥ 1 and k ≥ 1, strictly beating n_(λ)t for every t ≥ 3 when k ≥ 2t. This is not the best known explicit redundancy: Ge, Xu, Zhang, and Zhang (Theorem 2.4, where log denotes log₂) give explicit symmetric Hamming-weight FCCs of redundancy r = 4t + p − ⌈log₂(2t + 1)⌉ whenever 2^⌈log_2(2t+1)⌉-(2t+1)≤ 2^(2)/(3)⌈log_2(2t+1)⌉ (with p the binary Hamming weight of 2^(⌈log₂(2t + 1)⌉) − (2t + 1)), specializing to 4t − ⌈log₂t⌉ when t + 1 is a power of two (e.g., t = 31 gives 119, while the condition fails at t = 32), and every symmetric FCC for t errors is an AFCC; the contribution here is the universal Construction 3 form valid for every t ≥ 1. To our knowledge, no prior work establishes this closed form for S(M, t) (M ≥ 4, t ≥ max (1, M − 2)) or this universal explicit ≤ 5t Construction 3 upper bound.

Open question. For any sequence k = k(t) ≥ 2t, whether liminf_(t → ∞)r_(w)(k(t), t₁, t₀)/t and limsup_(t → ∞)r_(w)(k(t), t₁, t₀)/t coincide, and their values in [3, 4] remain open: the lower end 3 follows from Corollary (in the paper)(3), while the explicit symmetric construction of Ge et al. [cited in the paper] (Theorem 2.4, transferred to AFCCs by [cited in the paper]) bounds liminf_(t → ∞)r_(w)(k(t), t₁, t₀)/t ≤ 4 along the subsequence t = 2^(s) − 1 and does not by itself bound the limsup (our Theorem (in … Start here. Extend the verifier to search two-shell parity assignments for t = 4, 5, 6 and compare them with the exact value 9 at t = 4 (TABLE V) and the r = 10 and r = 12 examples for t = 4, 5 in [cited in the paper], and formalize the derivation …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_afcc-hamming-weight-plotkin-sylvester.pdf |  | `fd3a10d9aa49875ac4439c7cfd1af89bc1b9772e2ad8c4739d0ab1926268c054` | [Zenodo](https://zenodo.org/records/25770194/files/Jung_2026_afcc-hamming-weight-plotkin-sylvester.pdf?download=1) |
| afcc-hamming-weight-plotkin-sylvester-reproduction-1.0.4.zip |  | `10dc79b1c206ff5565f0810452eb48f24c9f31515dec71438a6cb68a1bda247d` | [Zenodo](https://zenodo.org/records/25770194/files/afcc-hamming-weight-plotkin-sylvester-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `afcc_hamming_weight_proof.lean`: `'RajanAFCCHammingWeight.thm12_exact_S_table_and_small_t_5t_closure' does not depend on any axioms`
- `verify_afcc_hamming_weight_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `verify_afcc_hamming_weight.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25770194](https://doi.org/10.5281/zenodo.25770194) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25753480](https://doi.org/10.5281/zenodo.25753480) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25614808](https://doi.org/10.5281/zenodo.25614808) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25577961](https://doi.org/10.5281/zenodo.25577961) |

## Cite

```bibtex
@misc{jung25577960,
  author = {Jung, Henry Chan},
  title = {Exact Closed-Form Plotkin Lower Bound and Explicit Linear-Redundancy Construction for Asymmetric Hamming-Weight Function-Correcting Codes},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25770194}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
