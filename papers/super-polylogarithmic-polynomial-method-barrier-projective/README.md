# Super-Polylogarithmic Polynomial-Method Barrier for Projective-Space Paging Weighing Tables

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25824657](https://doi.org/10.5281/zenodo.25824657) · [All versions: 10.5281/zenodo.25824656](https://doi.org/10.5281/zenodo.25824656) · [Zenodo record](https://zenodo.org/records/25824657)

**Keywords:** randomized paging, initial randomness, polynomial method, projective-space weighing tables, p-adic valuation, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Ruiqing Yan and Ting Gan (arXiv:2612.40597v1), we analyze the minimum overhead R_(proj)(k) of the projective-space weighing-table construction (Appendix B.1 Eq. (12)) used to bound the support size S(K) of optimal H_(K)-competitive randomized paging policies. Using the classical Babai–Frankl/Alon polynomial method extended to every prime power Q ≥ 3, we derive an exact dimension upper bound on k in terms of (Q, n, t) (). Coupled with the coset-disjointness budget Q^(n − 1) ≥ kQ^(t), this yields finite-m (m ≥ 16) regime inequalities and the asymptotic barrier log_2 R_proj(k)≥((1)/(√(2))-o(1))√(mlog_2 m) as m = log₂k → ∞ (), ruling out polylogarithmic S(K)/K² within the Eq. (12) framework. Next, p-adic valuations at upper-half primes p ∈ (K/2, K] prove that any Eq. (12) table encoding the paging increments d_j=(1)/(j(j-1)) requires k₀ ≥ π(K) − π(K/2), saving at most log₂(2ln K) bits of m (). Finally, inside Yan–Gan’s fixed Appendix B.3–B.5 recurrence, we machine-certify C< − 0.0800, improving −0.079 (). No stronger Eq. (12) barrier was found in a limited search; non-projective constructions remain open.

Open question. Continuing Yan and Gan [cited in the paper]: (1) Inside Eq. (in the paper), does there exist a family achieving log_2 R_proj(k)=O(√(mlog_2 m)) (matching Theorem (in the paper) up to a constant), or does every family require (√(m)log_2 m)? (2) Outside Eq. (in the paper), can a non-projective integer dictionary M ∈ ℤ^(N × k) achieve N = k(log k)^(O(1))?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_super-polylogarithmic-polynomial-method-barrier-projective.pdf |  | `aab04eae7d16d1531f05e3578092d0e15e2cae0d46accf59d15f942de680b0d4` | [Zenodo](https://zenodo.org/records/25824657/files/Jung_2026_super-polylogarithmic-polynomial-method-barrier-projective.pdf?download=1) |
| super-polylogarithmic-polynomial-method-barrier-projective-reproduction-1.0.0.zip |  | `d4f63a4023c3c4e1a702fc53602e58c2e6037c8cf39961a01d2210a8aae5ad73` | [Zenodo](https://zenodo.org/records/25824657/files/super-polylogarithmic-polynomial-method-barrier-projective-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_paging_projective_barrier.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25824657](https://doi.org/10.5281/zenodo.25824657) |

## Cite

```bibtex
@misc{jung25824656,
  author = {Jung, Henry Chan},
  title = {Super-Polylogarithmic Polynomial-Method Barrier for Projective-Space Paging Weighing Tables},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25824657}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
