# Chebyshev-Pell Filters for Bounded-Call Single-Sample XOS Prophet Inequalities

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25814112](https://doi.org/10.5281/zenodo.25814112) · [All versions: 10.5281/zenodo.25814111](https://doi.org/10.5281/zenodo.25814111) · [Zenodo record](https://zenodo.org/records/25814112)

**Keywords:** prophet inequality, XOS valuations, single-sample, Chebyshev polynomials, Bernstein filter, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Andrés Cristi and Jiechen Zhang (arXiv:2612.38511v1, 2026) established the optimal 1/2 single-sample prophet inequality for XOS valuations using 2 expected offline-oracle calls per buyer, and noted that truncating their geometric filter at r = d + 1 worst-case calls yields competitive ratio (1)/(2)-2^-(d+2). We replace geometric truncation with a non-adaptive degree-d Chebyshev–Pell filter π_d(p) = T_d+1(3)-T_d+1(2p-1)(T_d+1(3)+1)(2-p), proving universal Bernstein realizability 0 < b_(d, k) < 1 for all d ≥ 0 and all 0 ≤ k ≤ d. Strictly within the class of degree-d polynomial (Bernstein-realizable) filters satisfying (1 − p/2)π(p) ≤ 1/2, π̃_(d) is the unique minimax optimum, achieving ratio R_d = (1)/(2)-1T_d+1(3)+1 and Pell-square factorizations (R_(d) = (b_(m)/a_(m))² for even m = d + 1, (a_(m)/(2b_(m)))² for odd m). At equal worst-case budget r = d + 1, the error base improves from 2 to 3+2√(2)≈ 5.8284 (log_2(3+2√(2))≈ 2.543× fewer worst-case calls at fixed target error). Allowing γ ∈ (1/2, 1) yields the closed-form optimum R_1^* = 2√(3)-3 at d = 1 and exact rational lower-bound certificates R₂^(*) ≥ 4947/10000 and R₃^(*) ≥ 4991/10000. Exact pure-integer verification reproduces all tables under -I and -O identically and rejects all four negative controls.

Open question. Open: (1) Can multi-buyer history-dependent or correlated oracle queries break the Chebyshev–Pell barrier R_(d) at r = d + 1 worst-case calls? (2) What is the exact Pareto frontier between expected calls 𝔼[r] (Cristi–Zhang attains 𝔼[r] = 2 at R = 1/2) and worst-case calls r_(max) = d + 1 when combining early stopping with Chebyshev–Pell weights? Start here: Run python3 -I -B verify_xos_prophet_filter.py in the top-level directory to inspect all certified rows for d ≤ 7 and d ∈ {1, 2, 3} free-γ certificates.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_chebyshev-pell-filters-bounded-call-single.pdf |  | `b17bb12c54d1499c4858e467f1de03d9186b1f9db9e99f17bb1a871495d44e78` | [Zenodo](https://zenodo.org/records/25814112/files/Jung_2026_chebyshev-pell-filters-bounded-call-single.pdf?download=1) |
| chebyshev-pell-filters-bounded-call-single-reproduction-1.0.0.zip |  | `2a6dbbde2bf39851809caadf45691272babe1fe2286b168a00ab6df11363e740` | [Zenodo](https://zenodo.org/records/25814112/files/chebyshev-pell-filters-bounded-call-single-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_xos_prophet_filter.py` (-ISB, -ISBO): `XOS_PROPHET_FILTER_PASS_ALL=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25814112](https://doi.org/10.5281/zenodo.25814112) |

## Cite

```bibtex
@misc{jung25814111,
  author = {Jung, Henry Chan},
  title = {Chebyshev-Pell Filters for Bounded-Call Single-Sample XOS Prophet Inequalities},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25814112}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
