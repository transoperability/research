# Shifted Optimistic FTRL Cuts Adaptive Unconstrained Submodular Rounds to Eleven

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25868850](https://doi.org/10.5281/zenodo.25868850) · [All versions: 10.5281/zenodo.25831613](https://doi.org/10.5281/zenodo.25831613) · [Zenodo record](https://zenodo.org/records/25868850)

**Keywords:** unconstrained submodular maximization, adaptive complexity, optimistic FTRL, cocoercivity, lower bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We sharpen both the upper and lower adaptive-round bounds of Ene and Nguyen for maximizing a nonnegative submodular function f: 2^([n]) → ℝ_(≥ 0) without constraints. First, shifting the variational field by −2Dx reduces its Lipschitz constant from 8 to 6; this constant is asymptotically tight on unweighted coverage and uniquely optimal over the abstract matrix class ℳ_(EN) (). Second, shifted optimistic FTRL with weighted Young balancing (θ = 19/20) and conditional orthogonality of fresh gradient noise reduces expected rounds from 14 to 11 (tight rational witness: 32/3 ≈ 10.67), worst-case rounds from 2 + ⌈log_(13/12)(100/ϵ)⌉ to 2 + ⌈log_(10/9)(34/ϵ)⌉, and the (1/2 + 1/(4n))M extension from 15 to 12 expected rounds (). Third, geometric-ratio density estimation (r ∈ {3/2, 4/3}) and asymmetric variance splitting reduce the per-sample variance bound by 16.07×–20.29× and the post-batch-1 O(n/ϵ) query-complexity constant C_(Q) from the derived baseline 278.46 × 10⁶ to 29.11 × 10⁶ (9.6×, unchanged r = 2 density), 4.09 × 10⁶ (68.1×, r = 3/2), and 3.13 × 10⁶ (88.9×, r = 4/3), with explicit total-query accounting including batch-1 density construction (). Fourth, reparameterizing the lower-bound construction to (c, u) = (2, 3) with bias t = 2s_(*) and a rational Collatz–Wielandt certificate improves the exponential decay base from 64 to 9801/169 ≈ 57.994 (exact Perron root: 29+8√(13)≈ 57.844) for all m ≥ 3 (). Finally, we prove conic subadditivity and exact 1/8-cocoercivity of symmetric coverage at all uniform points for every n ≥ 2, yielding a conditional 𝔼[T] ≤ 8 frontier ().

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| shifted-optimistic-ftrl-cuts-adaptive-unconstrained-reproduction-1.0.3.zip | 149,692 | `22368d63ff0feff456366ba5e61d53a558559901f451cda799f50133432c26be` | [Zenodo](https://zenodo.org/records/25868850/files/shifted-optimistic-ftrl-cuts-adaptive-unconstrained-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_shifted-optimistic-ftrl-cuts-adaptive-unconstrained.pdf](Jung_2026_shifted-optimistic-ftrl-cuts-adaptive-unconstrained.pdf) | 135,700 | `f0336b8629d993e21bcccfb80fc944481c2acad099c8ac083fbcc5630279c013` | [Zenodo](https://zenodo.org/records/25868850/files/Jung_2026_shifted-optimistic-ftrl-cuts-adaptive-unconstrained.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `usm_shifted_ftrl_v102.tex`, `verify_usm_shifted_ftrl.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_usm_shifted_ftrl.py` (-ISB, -ISBO): `THM5_67_M0=-98 THM5_67_MJ=-17 ET_67=8 CS_CHECKS=135 KER_CHECKS=441`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25868850](https://doi.org/10.5281/zenodo.25868850) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25851374](https://doi.org/10.5281/zenodo.25851374) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25831614](https://doi.org/10.5281/zenodo.25831614) |

## Cite

```bibtex
@misc{jung25831613,
  author = {Jung, Henry Chan},
  title = {Shifted Optimistic FTRL Cuts Adaptive Unconstrained Submodular Rounds to Eleven},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25868850}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
