# Exact Closed-Form Plotkin Lower Bound and Explicit Linear-Redundancy Construction for Asymmetric Hamming-Weight Function-Correcting Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25614808](https://doi.org/10.5281/zenodo.25614808) · [All versions: 10.5281/zenodo.25577960](https://doi.org/10.5281/zenodo.25577960) · [Zenodo record](https://zenodo.org/records/25614808)

**Keywords:** function-correcting codes, binary asymmetric channels, Hamming weight, Plotkin bound, Sylvester-Hadamard codes, constant-weight codes, B2AGI, Transoperability, Theory of Transoperability, ToT, refined Plotkin bound, Sylvester--Hadamard matrices, constant-weight codes.\endsloppypar

## Abstract

Building on Hareesh K. and B. Sundar Rajan’s asymmetric function-correcting codes (AFCCs) for binary asymmetric channels (arXiv:2612.37558v1), we give new lower and upper bounds of linear order for the Hamming weight function w_(H): 𝔽₂^(k) → {0, …, k} with total error budget t = t₁ + t₀ and T = t + 1. First, we prove an exact closed form for the integer minimization quantity S(M, t) in their refined Plotkin bound for all M ≥ 2 and all t ≥ M − 1: S(M, t) = ⌊(3M² − 4M + 1)/4⌋(t + 1) − M(M − 1)(M + 1)/6, achieved with equality by a two-cluster weight vector. Optimizing odd M≈√(6(t+1))-1 yields the asymptotic lower bound r_w(k,t_1,t_0)≥ 3t+(11)/(3)-(4√(6))/(3)√(t+1)-(2)/(3(M+1)) whenever k + 1 ≥ M (in particular for k ≥ 2t at t ≥ 6), raising the analytic lower-bound coefficient from 2 to 3 asymptotically (finite-t values appear). Second, whereas establishes Gilbert–Varshamov-type and constant-weight existence upper bounds, applying the constant-weight parity observation of their Construction 2 and Remark 6 to Construction 3 (weight modulo T) with complemented rows of the Sylvester–Hadamard matrix gives an explicit, deterministic parity family achieving r_(w)(k, t₁, t₀) ≤ 5t for all t ≥ 1 and k ≥ 1, strictly beating n_(λ)t for every t ≥ 3 when k ≥ 2t. To our knowledge, no prior work establishes this closed form for S(M, t) (M ≥ 4, t ≥ M − 1) or this universal explicit ≤ 5t Construction 3 upper bound.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_afcc-hamming-weight-plotkin-sylvester.pdf](Jung_2026_afcc-hamming-weight-plotkin-sylvester.pdf) | 108,017 | `d9d19b914f3bfa0095e4fc3e0f069488914644eeeeb4337bc367c8f3199a4eb4` | [Zenodo](https://zenodo.org/records/25614808/files/Jung_2026_afcc-hamming-weight-plotkin-sylvester.pdf?download=1) |
| afcc-hamming-weight-plotkin-sylvester-reproduction-1.0.2.zip | 133,539 | `7aecdc67216ed925e1112b0bd1c02cd8a461346fb10bd6f085f0dcbdfe1b25ea` | [Zenodo](https://zenodo.org/records/25614808/files/afcc-hamming-weight-plotkin-sylvester-reproduction-1.0.2.zip?download=1) |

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
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25614808](https://doi.org/10.5281/zenodo.25614808) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25577961](https://doi.org/10.5281/zenodo.25577961) |

## Cite

```bibtex
@misc{jung25577960,
  author = {Jung, Henry Chan},
  title = {Exact Closed-Form Plotkin Lower Bound and Explicit Linear-Redundancy Construction for Asymmetric Hamming-Weight Function-Correcting Codes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25614808}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
