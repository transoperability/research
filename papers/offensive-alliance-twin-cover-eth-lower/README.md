# Offensive Alliance: Twin-Cover ETH Lower Bound and Distance-to-Class W[1]-Hardness

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25821840](https://doi.org/10.5281/zenodo.25821840) · [All versions: 10.5281/zenodo.25821839](https://doi.org/10.5281/zenodo.25821839) · [Zenodo record](https://zenodo.org/records/25821840)

**Keywords:** offensive alliance, twin cover, ETH lower bound, distance to star forest, distance to linear forest, distance to co-cluster, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Question: For Sangam Balchandar Reddy (Revisiting the Parameterized Complexity of Offensive Alliance, arXiv:2612.45405v1, submitted December 28, 2026, cs.DS; cs.CC), Section 5 asks five open questions: (1) is there a single-exponential O^(*)(2^(O(t))) FPT algorithm parameterized by twin cover t (improving O^(*)(2^(2^(O(t)))))? And what is the parameterized complexity by (2) distance to a star forest (dsf), (3) distance to a disjoint union of paths (ddp), (4) distance to co-cluster (dcc), and (5) modular-width? Boundary moved: We settle four of the five questions: under ETH, twin cover admits no 2^(o(tlog t)) ⋅ n^(O(1)) (nor 2^(o(tlog t)) ⋅ n^(o(t))) algorithm, ruling out single-exponential FPT; and Offensive Alliance is W[1]-hard parameterized by dsf, ddp, and dcc. Decisive argument: A zero-guard complementary-row reduction from {0, 1}-matrix ILP Feasibility gives tc(G_(M)) ≤ 2k + 1 for twin cover, while three tailored reductions from Unary Multidimensional Relaxed Subset Sum (MRSS) use zero-alliance star guards (dsf ≤ ℓ + 3), path-domino guards (ddp ≤ ℓ + 3), and a normalized complete-multipartite co-cluster (dcc ≤ ℓ + 1). Limit left: Parameterized complexity with respect to modular-width (mw) remains open (cographs with mw ≤ 2 are polynomial-time solvable, whereas general prime substitution nodes induce unary non-convex threshold systems).

Open question. Open question. The fifth question in Reddy (arXiv:2612.45405v1, Section 5)—parameterized complexity of Offensive Alliance by modular-width (mw)—remains open: cographs (mw ≤ 2) are polynomial-time solvable via O(n³) modular dynamic programming, whereas general prime substitution nodes induce unary non-convex threshold systems whose FPT vs. W[1]-hardness boundary is unresolved.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_offensive-alliance-twin-cover-eth-lower.pdf |  | `51a7e72910f1c92bbf5ec8c3d5d15b51420ea1f1a4f10fae0a0216017241fa96` | [Zenodo](https://zenodo.org/records/25821840/files/Jung_2026_offensive-alliance-twin-cover-eth-lower.pdf?download=1) |
| offensive-alliance-twin-cover-eth-lower-reproduction-1.0.0.zip |  | `9ce90006bcc633b5a3b14fb336b016cf4cccd3b1eb3a4a9f1699d9f64babb62d` | [Zenodo](https://zenodo.org/records/25821840/files/offensive-alliance-twin-cover-eth-lower-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_offensive_alliance.py` (-ISB, -ISBO): `ALL_CHECKS_PASS=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821840](https://doi.org/10.5281/zenodo.25821840) |

## Cite

```bibtex
@misc{jung25821839,
  author = {Jung, Henry Chan},
  title = {Offensive Alliance: Twin-Cover ETH Lower Bound and Distance-to-Class W[1]-Hardness},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821840}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
