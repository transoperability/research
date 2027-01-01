# Linear and Quadratic Lists Below Capacity for Prime-Field Reed–Solomon Codes at Every Rate

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25607314](https://doi.org/10.5281/zenodo.25607314) · [All versions: 10.5281/zenodo.25550982](https://doi.org/10.5281/zenodo.25550982) · [Zenodo record](https://zenodo.org/records/25607314)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, linear, quadratic lists below capacity, prime-field reed–solomon codes, Reed-Solomon codes

## Abstract

Alrabiah, Goyal, and Guruswami (arXiv:2611.07607v1, Section 4) construct linear-sized lists of codewords below capacity for full-length Reed–Solomon codes over prime fields 𝔽_(p) with p ≡ 2 (mod 3), using shifted cubes f_(a)(X) = (X + a)³ − a³ on a single multiplicative subgroup H ⊆ 𝔽_(p)^(×) of index m ≡ 2 (mod 3); their construction lies at rate R ≈ 2/(3m) ≤ 1/3, and their ℓ-fold product amplification for polynomial lists Ω(n^(ℓ)) lies at rate R = Θ(1/ℓ). Here we extend that framework along two elementary directions: replacing the single subgroup H with a union U_c = _j=0^c-1γ^j H of c cosets (1 ≤ c ≤ m − 1), and replacing the cube with any odd prime power q ≥ 3 (and its two-fold iteration). In, for every odd prime q ≥ 3, every m ≥ 2 with m ≢ 0, 1 (mod q), every 1 ≤ c ≤ m − 1, and every prime p ≡ 1 − m (mod qm) with p ≥ (2q − 1)m + 1, the full-length code RS(𝔽_(p), k) with t = (p − 1)/m, r₁ = (t + 1)/q, and k = ct − r₁ + 1 has at least p distinct codewords at Hamming distance exactly p − ct from y = (α^(ct))_(α ∈ 𝔽_(p)). Its asymptotic rate (qc − 1)/(qm) is dense in (0, 1), and for q ≥ 5 it covers infinitely many primes p ≡ 1 (mod 3). In, composing two shifted q-th powers f_(u₁, u₂)(X) = ((X + u₁)^(q) − u₁^(q) + u₂)^(q) − u₂^(q) over U_(c) yields at least (p − 1)⌈p/q⌉ + p = Ω_(q)(p²) distinct codewords at distance exactly p − ct from y, for all primes p ≡ 1 − m (mod q²m) above an explicit threshold, with asymptotic rate (q²c − 1)/(q²m) dense in (0, 1). In both theorems, the gap below list-decoding capacity is (r₁ − 1)/p ≈ 1/(qm) (resp. 1/(q²m)): it is a positive constant for fixed (q, m) and shrinks as the rate approaches 1. All proofs are self-contained and accompanied by read-only integer verifiers in Python and ISO C99, plus a Lean 4 formalization file.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| linear-quadratic-lists-below-capacity-prime-reproduction-1.0.1.zip |  | `3819391071d6421c245c9f6307f8e2f3320014d9af8c2765312354da6ed0f924` | [Zenodo](https://zenodo.org/records/25607314/files/linear-quadratic-lists-below-capacity-prime-reproduction-1.0.1.zip?download=1) |
| Jung_2026_linear-quadratic-lists-below-capacity-prime.pdf |  | `735ae2e954cd18e0e709976ebd7126b77cffc1c004036f90568486e7970007c0` | [Zenodo](https://zenodo.org/records/25607314/files/Jung_2026_linear-quadratic-lists-below-capacity-prime.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_allrate_rs.c` (-O0, -O3): `STATUS=ALL_PASS`
- `AllRateRSListProof.lean`: `'GuruswamiAllRateRSList.concrete_params_verified' does not depend on any axioms`
- `check_theorem1_direct.py` (-ISB, -ISBO): `skip (7, 71, 5, 4) (not p = 1-m mod qm)`
- `verify_allrate_rs.py` (-ISB, -ISBO): `STATUS=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25607314](https://doi.org/10.5281/zenodo.25607314) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25550983](https://doi.org/10.5281/zenodo.25550983) |

## Cite

```bibtex
@misc{jung25550982,
  author = {Jung, Henry Chan},
  title = {Linear and Quadratic Lists Below Capacity for Prime-Field Reed–Solomon Codes at Every Rate},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25607314}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
