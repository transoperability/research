# Scalar Contraction for Rank-One Transfer Chains

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25751821](https://doi.org/10.5281/zenodo.25751821) · [All versions: 10.5281/zenodo.24874749](https://doi.org/10.5281/zenodo.24874749) · [Zenodo record](https://zenodo.org/records/25751821) · [한국어](README_KO.md)

**Keywords:** rank-one matrices, transfer matrices, generating functions, weighted walks, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A product of rank-one transfer matrices reduces to a boundary outer product and a scalar product of consecutive contractions. Over an integral domain, a chain of nonzero rank-one factors vanishes if and only if some consecutive contraction vanishes, whereas over a ring with zero divisors the chain can vanish after several nonzero contractions. We extend the prior analysis in five directions: (i) over an arbitrary commutative ring R, we characterize vanishing via Ann_(R)(I(u₁)I(v_(n))) and derive the exact nilpotency index n_(min) over ℤ/mℤ from prime-power valuations; (ii) for inhomogeneous chains M₁⋯M_(n) over ℤ/mℤ, we establish the Chinese Remainder and p-adic valuation-sum criterion ∑_i=1^n-1 v_p^*(v_i^Tu_i+1) ≥ v_p(m) - v_p(g_1,n) (witnessed over ℤ/36ℤ); (iii) we prove the quadratic identity M² = (v^(T)u)M, exact rank-one resolvent, characteristic polynomial λ^(d − 1)(λ − c), field-level minimal polynomial and Jordan–diagonalizability dichotomy, and denominator-cleared Sherman–Morrison perturbation identity over R; (iv) we establish exact closed forms, trace and all-lengths boundary generating series, and periodic nilpotency index N_(min) over ℤ/mℤ for k-periodic inhomogeneous chains (M₁⋯M_(k))^(N); and (v) we generalize the two-state walk generating polynomial to arbitrary d-state rank-one transition rules.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| rank-one-transfer-chains-reproduction-1.0.5.zip |  | `ceaabc60f2d85357c73a138533096dc99a4d677504d5c56e5a84632dbcba561b` | [Zenodo](https://zenodo.org/records/25751821/files/rank-one-transfer-chains-reproduction-1.0.5.zip?download=1) |
| Jung_2026_rank-one-transfer-chains.pdf |  | `906062485e49f5f14a9e073ed29a28f106f34cf312e4775cfd7356c1d73caf30` | [Zenodo](https://zenodo.org/records/25751821/files/Jung_2026_rank-one-transfer-chains.pdf?download=1) |

## Machine check before release

- `RankOne.lean`: `'RankOneTransfer.determinant_zero' depends on axioms: [propext, Quot.sound]`
- `check_rank_chain.py` (-ISB, -ISBO): `RANK_CHAIN_PASS pairs=6561 walk2=8 walk3=4 ring_controls=3 quad_id=1 crt_inhomog=1 resolvent=2 charpoly_sm=1 periodic=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25751821](https://doi.org/10.5281/zenodo.25751821) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25739191](https://doi.org/10.5281/zenodo.25739191) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984364](https://doi.org/10.5281/zenodo.24984364) |

## Cite

```bibtex
@misc{jung24874749,
  author = {Jung, Henry Chan},
  title = {Scalar Contraction for Rank-One Transfer Chains},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25751821}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
