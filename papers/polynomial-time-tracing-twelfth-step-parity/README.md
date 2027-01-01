# Polynomial-Time Traitor Tracing and Sub-Threshold Ceilings for Traceability Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25833360](https://doi.org/10.5281/zenodo.25833360) · [All versions: 10.5281/zenodo.25821285](https://doi.org/10.5281/zenodo.25821285) · [Zenodo record](https://zenodo.org/records/25833360)

**Keywords:** traceability codes, traitor tracing, list decoding, Cramér MGF, Maclaurin inequality, B2AGI, Transoperability, Theory of Transoperability, ToT, Cram\'er MGF

## Abstract

We address two open problems from Section VI (Discussion) of Hong-Bin Chen (arXiv:2612.43527v1 [cs.IT, math.CO], 27 December 2026) on positive-rate t-traceability codes above and below the threshold alphabet q_(t) = t² − ⌊t/2⌋. First, for fixed (t, q, B) (t ≥ 3, B ≥ 1) on Chen’s unmodified concatenated code C = RS_(N)(K) ∘ A with inner blocklength m_(in) = γlog_(q)N and total length n = Nm_(in), inner maximum-agreement decoding coupled with Sudan’s multiplicity-1 list decoder runs in O_(t, q)(n³/log³n) time and outputs a non-empty traitor subset L ⊆ P with zero false positives. Second, at a strictly lower positive outer rate ρ < 4/(t(t + 1)²(B(t − 1) + 1)²) (t ≥ 2, overall q-ary rate R = ρ/γ > 0), Top-t inner candidate lists coupled with Guruswami–Sudan list recovery perform exact global nearest-neighbor decoding in poly_(t, q)(n) time. Third, we evaluate exact rational expectations 𝔼_(q)[W_(t)] for t ∈ {3, 4, 5, 6} with pure-integer Cramér MGF certificates at (3, 8) and (4, 14), and derive an asymptotic q⁻³ twelfth-step parity law for t ≥ 5 showing a 7× odd-versus-even expectation-magnitude ratio at q = q_(t). Fourth, strictly within the average-parent 3-traceability class (Chen’s Lemma 2 sufficiency class) without minimum-distance assumptions, we prove exact blocklength-independent ceilings M_(avg)(q, 3) ∈ {3, 5, 8, 20,185} for q = 3, …, 7. No prior derivation of these four results was found in a limited search of Hexagon and Zenodo.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_polynomial-time-tracing-twelfth-step-parity.pdf |  | `2d76cf1ee0568d0caedc2dcc7e67c4132ccf2557d2e73f81ae204f70f1a3375f` | [Zenodo](https://zenodo.org/records/25833360/files/Jung_2026_polynomial-time-tracing-twelfth-step-parity.pdf?download=1) |
| polynomial-time-tracing-twelfth-step-parity-reproduction-1.0.2.zip |  | `c4800350bfc5069d26faf89f2174499922a100d86756639b58872ff674d5783b` | [Zenodo](https://zenodo.org/records/25833360/files/polynomial-time-tracing-twelfth-step-parity-reproduction-1.0.2.zip?download=1) |

## Machine check before release

- `verify_traceability_tracing_ceiling.py` (-ISB, -ISBO): `TRACEABILITY_TRACING_CEILING=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25833360](https://doi.org/10.5281/zenodo.25833360) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25831117](https://doi.org/10.5281/zenodo.25831117) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821286](https://doi.org/10.5281/zenodo.25821286) |

## Cite

```bibtex
@misc{jung25821285,
  author = {Jung, Henry Chan},
  title = {Polynomial-Time Traitor Tracing and Sub-Threshold Ceilings for Traceability Codes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25833360}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
