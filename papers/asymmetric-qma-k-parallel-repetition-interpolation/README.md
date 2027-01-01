# Asymmetric QMA(k) Parallel Repetition, Interpolation Barriers, and Concurrence Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25835530](https://doi.org/10.5281/zenodo.25835530) · [All versions: 10.5281/zenodo.25835529](https://doi.org/10.5281/zenodo.25835529) · [Zenodo record](https://zenodo.org/records/25835530)

**Keywords:** QMA(k) parallel repetition, conjugate pairing, separable support function, Schatten channel norms, Wootters concurrence, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Guo, Yao, and Zhou (arXiv:2612.47141v1, [quant-ph; cs.IT], submitted December 29, 2026) prove exact multiplicativity of the separable support function across conjugate test pairs, h_sep(M M) = h_sep(M)^2, and derive four consequences: direct n-fold QMA(k) threshold parallel repetition with midpoint threshold x = (a + s)/2 and proof length n = ⌈4t/(a − s)²⌉ (cor:qma); oracle proof-length lower bounds for QMA(2) via a dyadic random-pair lemma (lem:random-pair, prop:qma2-proof-length); universal Schatten 1 → p channel-norm lower bounds via integer-to-real interpolation (lem:interpolation) with exponent α_(p), leaving open whether c_(p)^(*) = 1/2 for all non-integer p > 1 (Open Problem 1); and an amplitude-damping separation (prop:damping-separation) motivated by Conjecture 2 (E_(C)(ρ) ≥ E_(R)(ρ)). We establish five structural, algorithmic, and barrier results directly on this framework. (1) Balancing the asymmetric Pinsker exponents 2(a − x)² = (x − s)² sharpens cor:qma’s midpoint choice universally to x_P^* = (2-√(2))a + (√(2)-1)s (1.3726× shorter proofs for every (a, s)), with rational certificate x_(rat) = (7a + 5s)/12 (49/36 = 1.3611×) and exact KL balancing yielding 1.454×–4.944× compression (with (1, 1/3) attained at the boundary x = a = 1). (2) Replacing dyadic splits in lem:random-pair with balanced binary-tree recursion yields the exact Mersenne closed form F(2^(ℓ + 1) − 1) = (ℓ + 1)(2^(ℓ) − 1), strictly beating ⌊log₂L⌋ for every ℓ ≥ 1. (3) We prove that black-box interpolation from integer orders alone cannot improve α_(p) to 1/2 for any non-integer p > 1, and derive exact interval minima min_p∈[m,m+1]α_p = 1 - m(m-√(m^2-1)) with defect bound 1 − 2α_(p) ≤ 1/(4m² − 3). (4) For the amplitude-damping family, we compute exact Wootters concurrence C() = 2√(at), prove E_(F)/E_(R) = 1 + O(log L/L) and E_(I)/E_(R) ≤ 1/2 + O(log L/L) (L = log (1/t)), and localize any violation of Conjecture 2 to strict E_(F) non-additivity. (5) In prop:qma2-proof-length, lifting the threshold from 7/12 to 2/3 − δ improves the leading t-coefficient by up to +14.3% in the fixed-δ, large-t regime, with an explicit Ω(δ⁻²) constant-term trade-off as δ → 0.

Open question. (Black-box no-go sharpness.) Scoped strictly to black-box interpolation from integer orders alone, the explicit concave piecewise-linear profile _*(q) = min(q - 1, (p-1)/(p) q) satisfies all concavity and integer-order hypotheses of lem:interpolation while attaining α_(p) identically. (Interpolating against u = 0 yields the strictly weaker (p-1)/(2p) on 1 < p < 2.) Hence proving c_(p)^(*) = 1/2 for non-integer p > 1 (Open Problem 1) cannot follow from black-box interpolation of integer orders alone.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_asymmetric-qma-k-parallel-repetition-interpolation.pdf |  | `4688cc8af84b186030f774bb64651a0d050b75875a391e2e8ccd02758dab72ec` | [Zenodo](https://zenodo.org/records/25835530/files/Jung_2026_asymmetric-qma-k-parallel-repetition-interpolation.pdf?download=1) |
| asymmetric-qma-k-parallel-repetition-interpolation-reproduction-1.0.0.zip |  | `de95a7259e1932ee19c8e4b9de6708e1e74a426c370201a2c88bc2febe1affac` | [Zenodo](https://zenodo.org/records/25835530/files/asymmetric-qma-k-parallel-repetition-interpolation-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_guo_yao_zhou_2612_47141.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_guo_yao_zhou_2612_47141.lean`: `'thm5_perfect_completeness_gain' depends on axioms: [propext, Quot.sound]`
- `verify_guo_yao_zhou_2612_47141.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25835530](https://doi.org/10.5281/zenodo.25835530) |

## Cite

```bibtex
@misc{jung25835529,
  author = {Jung, Henry Chan},
  title = {Asymmetric QMA(k) Parallel Repetition, Interpolation Barriers, and Concurrence Bounds},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25835530}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
