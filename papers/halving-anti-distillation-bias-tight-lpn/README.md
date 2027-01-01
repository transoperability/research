# Halving Anti-Distillation Bias with Tight LPN Floors and Multi-Block Attacks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25835488](https://doi.org/10.5281/zenodo.25835488) · [All versions: 10.5281/zenodo.25835487](https://doi.org/10.5281/zenodo.25835487) · [Zenodo record](https://zenodo.org/records/25835488)

**Keywords:** model anti-distillation, Chebyshev-Offset estimator, Gap PAC learning, stateful LPN, Planted XOR, paraphrase caching, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Ghazi, Manurangsi, and Steinke (arXiv:2612.45912v1, [stat.ML; cs.CR; cs.LG], submitted December 29, 2026, to appear at ICLR 2027) establish a theoretical framework for interactive model anti-distillation: an information-theoretic bound γ = 2(α + |H|/n), a computational equivalence between memoryless universal distillation and distribution-free Gap PAC learning, a stateful LPN defense on hashed parities, and an undetectable one-round Planted XOR attack at α = d^(−1/2 − ϵ). They leave open pushing the undetectable attack past α = d^(−1/2) (Appendix B.7) and formalizing smoothness and paraphrase-averaging failures of exact-match caching (Section 7). We establish five advances addressing these theorems and both open problems. (1) For proper distillation (ĥ ∈ ℋ), the factor 2 on α is exact (2(1 − 1/k)α → 2α on k-spike classes), while for improper randomized distillation (ĥ: 𝒳 → Δ(𝒴)) against sequential 1-query-per-round stateful α-accurate servers (R = n, subsuming all memoryless servers), the Chebyshev-Offset estimator attains risk ≤ α + |H|/(2n) + δ for any δ-approximate minimizer (δ = 0 for finite ℋ, 𝒴), halving the bias 2α → α and compressing the statistical term by 2√(2)×; for arbitrary R-round batch stateful servers, proper ERM separately attains 2α + |H|/(2n). (2) We exhibit an exact 3-atom sharpness witness achieving Risk = γ + α in the PAC-to-distillation direction, and eliminate the +ε output-risk penalty in the converse via truncated empirical expectation and one-sided Hoeffding, achieving (α − ε, γ + α − ε + η)-Gap PAC learning with > 10× sample compression at θ = 1/4. (3) For the stateful LPN hashed-parity defense, we prove the exact minimax floor (1)/(2) - δ_n((1)/(2)-p) - negl(d), removing dependence on random-oracle queries q (δ_(n + q) → δ_(n)) and matching the heavy-hitter memorization attack. (4) Using a deterministic Johnson-Incidence Contraction Lemma and a K = ⌈2/β⌉-block schedule under the Planted XOR premise XOR_(n^(1 − Θ(β)), n^(Θ(β))), we obtain one-round undetectable exact recovery for every constant β ∈ (0, 1/2] (α = d^(−β), closing the β = 1/2 endpoint), and explain the constant-α barrier via exact weight-t bias decay (1 − 2α)^(t). (5) We formalize paraphrase majority-vote collapse over clusters of size ≥ 2r + 1 with exact binomial tail ≤ p(4p(1 − p))^(r), prove canonical-quotient caching restores Theorem 3’s exact floor, and give an L(m − 1)/2 block-caching lower bound for L-Lipschitz classes.

Open question. Improper bounds for arbitrary R-round batch stateful servers. Theorem (in the paper)(c) halves the irreducible bias from 2α to α against sequential R = n stateful servers via the martingale Chebyshev-Offset estimator, while Theorem (in the paper)(d) retains 2α for arbitrary R-round batch proper ERM. Determining whether an improper estimator attains α + o(1) against adaptive batch stateful servers with R ≪ n remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_halving-anti-distillation-bias-tight-lpn.pdf |  | `0061fb7395869195a21609c29823b6a60900b6bb3c2fb378464ea3df3be97455` | [Zenodo](https://zenodo.org/records/25835488/files/Jung_2026_halving-anti-distillation-bias-tight-lpn.pdf?download=1) |
| halving-anti-distillation-bias-tight-lpn-reproduction-1.0.0.zip |  | `4734299007249abb15d358a7df90fe63e63383b35f97db694d72684cd1b1c1c2` | [Zenodo](https://zenodo.org/records/25835488/files/halving-anti-distillation-bias-tight-lpn-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_ghazi_manurangsi_steinke_2612_45912.c` (-O0, -O3): `ALL_CHECKS_PASSED ARXIV=2612.45912`
- `verify_ghazi_manurangsi_steinke_2612_45912.lean`: `'thm5_quotient_cache_security_monotone' depends on axioms: [propext, Quot.sound]`
- `verify_ghazi_manurangsi_steinke_2612_45912.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED ARXIV=2612.45912`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25835488](https://doi.org/10.5281/zenodo.25835488) |

## Cite

```bibtex
@misc{jung25835487,
  author = {Jung, Henry Chan},
  title = {Halving Anti-Distillation Bias with Tight LPN Floors and Multi-Block Attacks},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25835488}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
