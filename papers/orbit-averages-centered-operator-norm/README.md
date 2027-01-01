# Orbit Averages and the Centered Operator Norm

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25660256](https://doi.org/10.5281/zenodo.25660256) · [All versions: 10.5281/zenodo.24898721](https://doi.org/10.5281/zenodo.24898721) · [Zenodo record](https://zenodo.org/records/25660256) · [한국어](README_KO.md)

**Keywords:** orbit averaging, stochastic matrices, spectral decomposition, operator norms, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a π-reversible Markov kernel K commuting with a finite permutation group G preserving a strictly positive stationary distribution π on a finite state space X, the centered operator norm ∥K − J∥_(L²(π)) decomposes as max {∥K(P − J)∥_(L²(π)), ∥K(I − P)∥_(L²(π))}, where P is the π-orthogonal orbit-averaging projection and J projects onto constants. We characterize when the orbit-quotient norm ∥K(P − J)∥_(L²(π)) recovers the full norm, establish the strict-separation phase boundary (1 − ϵ)|2m − 1| < 1 − ϵ across a two-parameter family on {0, 1}², construct a strictly non-uniform π_(1/3)-reversible realization with zero quotient norm and full norm 1 − ϵ, and exhibit a lumpable non-reversible nilpotent kernel whose diagonal blocks and spectral radius vanish while |K - J|_2 = 1/√(2) > 0. Relaxing both G-equivariance and π-reversibility, we prove the exact commutator identity ∥[K, P]∥_(L²(π)) = max {∥B∥_(L²(π)), ∥C∥_(L²(π))} on im (P − J) ⊕ ker P, deduce the sharp two-sided envelope max {M_(diag), ∥[K, P]∥} ≤ ∥K − J∥_(L²(π)) ≤ M_(diag)+∥[K, P]∥ (hence 0 ≤ ∥K − J∥_(L²(π)) − M_(diag) ≤ ∥[K, P]∥_(L²(π))), and construct a three-parameter π-reversible non-equivariant family on {0, 1}² proving that reversibility alone fails block-max decomposition and that both envelope endpoints are attained. An exact rational Python 3 script verifies all 25 uniform kernels, 5 non-uniform reversible kernels, the lumpable non-reversible counterexample, 9 reversible non-equivariant kernels, and 1 non-G-invariant negative control.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| orbit-averages-centered-operator-norm-reproduction-1.0.3.zip |  | `574d8451315f404cd872bdc41152cd10992c52f424df91dc1791061cb3211503` | [Zenodo](https://zenodo.org/records/25660256/files/orbit-averages-centered-operator-norm-reproduction-1.0.3.zip?download=1) |
| Jung_2026_orbit-averages-centered-operator-norm.pdf |  | `c0e37dc559258bd17a066d8d0f483b2b4cc87e924e519daede5e0086866a3101` | [Zenodo](https://zenodo.org/records/25660256/files/Jung_2026_orbit-averages-centered-operator-norm.pdf?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ORBIT_BLOCKS_PASS kernels=25 strict_quotient=12 nonuniform=5 lump_nonrev=1 rev_neq=9 sharp_lower=1 sharp_upper=4 neg_ctr`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25660256](https://doi.org/10.5281/zenodo.25660256) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984516](https://doi.org/10.5281/zenodo.24984516) |

## Cite

```bibtex
@misc{jung24898721,
  author = {Jung, Henry Chan},
  title = {Orbit Averages and the Centered Operator Norm},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25660256}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
