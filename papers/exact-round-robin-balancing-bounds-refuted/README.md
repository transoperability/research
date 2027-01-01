# Exact Round-Robin Balancing Bounds, Refuted Analogues, and Tail Lock-In for Decreasing Sequences

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25821804](https://doi.org/10.5281/zenodo.25821804) · [All versions: 10.5281/zenodo.25821803](https://doi.org/10.5281/zenodo.25821803) · [Zenodo record](https://zenodo.org/records/25821804)

**Keywords:** round-robin allocation, LPT, behind-first rule, majorization, decreasing sequences, tail persistence, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Question: For Burak Arslan (Balancing a decreasing sequence under a round-robin constraint, arXiv:2612.46879v1, submitted December 29, 2026, cs.GT; cs.DS; math.CO), Section 9 poses four questions: (Q1) super-polynomial profile decay such as e^(−1/(1 − x)); (Q2) how much a justified rule can beat LPT (prior n = 2 example 21/20); (Q3) best constant for S_(k)(y)/S_(k)(z) when 2 ≤ k ≤ n − 2; and (Q4) whether LPT-majorized-by-BF extends to uniform speeds or identical-order (IDO) valuations. Boundary moved: We settle Q2 completely for n = 2 across all lengths m ≥ 1 (sharp supremum 11/10, plus improved n = 3 witness 15/14), refute all three Q4 variants at n = 2 with strict reverse-dominance witnesses, build a three-tier sharp lower-bound hierarchy for Q3, and prove a universal two-sided tail lock-in theorem and doubling-ratio barrier for Q1. Decisive argument: Truncating after the last makespan-increasing item reduces Q2 (n = 2) to m ≤ 8 and 1,320 exact integer-simplex patterns; explicit cross-multiplied witnesses reverse both loads in Q4; cyclic, dummy-padded, and remainder-padded block constructions beat Arslan’s divisibility bound in Q3; and D_(r) ≥ |D_(r − 1) − δ_(r)| forces lock-in under super-geometric decay in Q1. Limit left: Exact all-m Q2 suprema for n ≥ 3, matching upper bounds for Q3 when 2 ≤ k ≤ n − 2, and profile-specific e^(−1/(1 − x)) divergence in Q1 remain open.

Open question. Open questions. (1) Q2 for n ≥ 3: what is the exact all-m supremum of max (y_(LPT))/max (y_(J)) for n ≥ 3 (currently ≥ 15/14 at n = 3)? (2) Q3 upper bounds: what multi-player exchange potential yields a matching upper bound for S_(k)(y)/S_(k)(z) when 2 ≤ k ≤ n − 2? (3) Q1 profile-specific rate: does the explicit profile e^(−1/(1 − x)) exhibit unbounded D_(R)/δ_(R) under BF as R → ∞?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-round-robin-balancing-bounds-refuted-reproduction-1.0.0.zip |  | `9b0122440cf39bed9ac2947e96f5c2c2c99c219706ccebce4f9818fbb9dfc830` | [Zenodo](https://zenodo.org/records/25821804/files/exact-round-robin-balancing-bounds-refuted-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-round-robin-balancing-bounds-refuted.pdf |  | `d31e77c3a66535021b0567470b640a37339df9304dbbdc1ca34f6d4e6c20b611` | [Zenodo](https://zenodo.org/records/25821804/files/Jung_2026_exact-round-robin-balancing-bounds-refuted.pdf?download=1) |

## Machine check before release

- `verify_round_robin_balancing.py` (-ISB, -ISBO): `round_robin_balancing_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821804](https://doi.org/10.5281/zenodo.25821804) |

## Cite

```bibtex
@misc{jung25821803,
  author = {Jung, Henry Chan},
  title = {Exact Round-Robin Balancing Bounds, Refuted Analogues, and Tail Lock-In for Decreasing Sequences},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821804}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
