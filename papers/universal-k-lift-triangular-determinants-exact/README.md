# Universal k-Lift and Triangular Determinants, the Exact Asymptotic Limit lim c*(r) = 1/4, and Exact Closed-Form Constants c*(4m) = 1/4 and c*(4m - 1) = m/(4m - 1) on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25466828](https://doi.org/10.5281/zenodo.25466828) · [All versions: 10.5281/zenodo.25466827](https://doi.org/10.5281/zenodo.25466827) · [Zenodo record](https://zenodo.org/records/25466828)

**Keywords:** cut cone, Lorentz metric, weight height, asymptotic constant 1/4, k-lift determinant, triangular determinant, multi-positive partitions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Resolving Open Question 1 of, we prove the exact asymptotic limit lim_(r → ∞)c^(*)(r) = 1/4 for the global symmetric weight-height constant c^(*)(r):= sup_(d ≥ 2, s ≥ 2, q)H^(*)(d^(r); q)/max (rd, Q) on the Lorentz cut-cone boundary, and determine c^(*)(r) in exact closed form for half of all multiplicities r ≥ 7. The proof requires only two completely elementary, closed-form (r + s) × (r + s) determinant constructions sharing the identical magnitude 2(d - 1)^r - 1_j=1^s (q_j - 1) > 0. First, in the small-Q regime 4 ≤ Q ≤ r − 1 (r ≥ 5), setting k:= ⌈r/Q⌉ ≥ 2 and v = (kd, …, kd) yields a universal block-diagonal k-lift determinant certifying H^(*)(d^(r); q) ≤ d⌈r/Q⌉ and ratio ≤ ⌈r/Q⌉/r (Theorem 1). Second, across the entire complementary regime Q ≥ r (r ≥ 5), setting v = (d, …, d) and u = (1, 1, 1, u₄, …, u_(r)) summing to Q yields a universal lower-triangular determinant certifying H^(*)(d^(r); q) ≤ max (d, ⌈(Q − 3)/(r − 3)⌉), which satisfies ratio ≤ 1/4 unconditionally for every r ≥ 7 via (r − 2)(r − 7) ≥ 0 (Theorem 2). Combining Theorems 1–2 with the q = (2, 2) lower barrier establishes 1/4 ≤ c^(*)(r) ≤ ⌈r/4⌉/r ≤ 1/4 + 3/(4r) for all r ≥ 7, yielding lim_(r → ∞)c^(*)(r) = 1/4 together with exact closed forms c^(*)(4m) = 1/4 and c^(*)(4m − 1) = m/(4m − 1) for every integer m ≥ 2 (Corollary 1). A pure-rational verifier audits 1,011 exact determinant and family checks with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-k-lift-triangular-determinants-exact.pdf |  | `af9fdd6a6b526cc16be707c130e9076f3233fee76ff3bd549c2bb72a7d781c49` | [Zenodo](https://zenodo.org/records/25466828/files/Jung_2026_universal-k-lift-triangular-determinants-exact.pdf?download=1) |
| universal-k-lift-triangular-determinants-exact-reproduction-1.0.0.zip |  | `6a01f44562cdd486b63539cc7758f63c70b0056a93036217d41928b8c123b5a0` | [Zenodo](https://zenodo.org/records/25466828/files/universal-k-lift-triangular-determinants-exact-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_asympquarter.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_asympquarter.py` (-ISB, -ISBO): `ALL_AUDITS_PASS: total_checks=1011, failures=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466828](https://doi.org/10.5281/zenodo.25466828) |

## Cite

```bibtex
@misc{jung25466827,
  author = {Jung, Henry Chan},
  title = {Universal k-Lift and Triangular Determinants, the Exact Asymptotic Limit lim c*(r) = 1/4, and Exact Closed-Form Constants c*(4m) = 1/4 and c*(4m - 1) = m/(4m - 1) on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466828}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
