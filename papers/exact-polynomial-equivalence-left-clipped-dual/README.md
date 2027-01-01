# Exact Polynomial Equivalence of the Left-Clipped Dual Handoff and Contact Guard and the One-Third Exclusion Barrier

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25876877](https://doi.org/10.5281/zenodo.25876877) · [All versions: 10.5281/zenodo.25419858](https://doi.org/10.5281/zenodo.25419858) · [Zenodo record](https://zenodo.org/records/25876877)

**Keywords:** exact rational arithmetic, mean-MAD-variance, third-moment envelope, Markov-Krein duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Exact certification of bounded-support mean–MAD–variance third-moment envelopes joins the unclipped right-endpoint envelope guarded by D < S_(L)² with the left-clipped three-point optimum certified by the concave dual condition Q(−L) > 0. We prove that on the guarded rational domain {(L, d, v) ∈ ℚ³: L ∈ (0, 1), d ∈ (0, 2LR), v < LR} (containing every feasible variance), these boundaries are algebraically identical: letting α₁ = (2LR − d)/(2L) > 0, D - S_L^2 = 4(2R-d) α_1(Ry_2 - L(1+L)) = (4L(2R-d) α_1)/(y_2+L) Q(-L),where y₂ + L = 2L(LR − v)/(2LR − d) > 0 iff v < LR. Hence Q(−L) = 0 ⇔ D = S_(L)² on this domain, with closed-form handoff variance v_(handoff) = d/R − L(1 + L) and (d, v)-independent contact atom y₂^(*)(L) = L(1 + L)/R. We show y₂^(*)(L) < R iffL<{1}{3}(with Q(−L) < 0 for allL≥{1}{3}, y₂ < R, y₂ + L > 0) and v_(handoff) > v_(2pt)^(L) iff d > L(1 + L). Pure exact-rational verification passes 11/11 checks on 1,230/1,230 sweep points and 30/30 algebraic handoff pairs using only fractions.Fraction and sys.

Open question. Global completeness below v_(2pt)^(L) inside the pocket: Determining the exact three-point or interior law governing the four unpinned sweep points j = 3, …, 6 (L=(1)/(5),d=(4)/(15),v<v_2pt^L,D>S_L^2) of [cited in the paper] remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-polynomial-equivalence-left-clipped-dual-reproduction-1.0.1.zip | 157,323 | `caeb20f4ac30649dcb961d6fa581f08f2d855689a6263212a5aeab5930e73ac5` | [Zenodo](https://zenodo.org/records/25876877/files/exact-polynomial-equivalence-left-clipped-dual-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-polynomial-equivalence-left-clipped-dual.pdf](Jung_2026_exact-polynomial-equivalence-left-clipped-dual.pdf) | 124,204 | `0085c622d174f7d566177cfe89264e78a47f5c399491d84394e23eb7a032cfbc` | [Zenodo](https://zenodo.org/records/25876877/files/Jung_2026_exact-polynomial-equivalence-left-clipped-dual.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_handoff.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_handoff.py` (-ISB, -ISBO): `SUMMARY PASSED=11 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25876877](https://doi.org/10.5281/zenodo.25876877) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25419859](https://doi.org/10.5281/zenodo.25419859) |

## Cite

```bibtex
@misc{jung25419858,
  author = {Jung, Henry Chan},
  title = {Exact Polynomial Equivalence of the Left-Clipped Dual Handoff and Contact Guard and the One-Third Exclusion Barrier},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876877}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
