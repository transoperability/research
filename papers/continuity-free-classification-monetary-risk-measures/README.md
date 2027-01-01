# Continuity-Free Classification of Monetary Risk Measures and an Elementary Non-Rectangular Robust MDP Class

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-27 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25661344](https://doi.org/10.5281/zenodo.25661344) · [All versions: 10.5281/zenodo.25586914](https://doi.org/10.5281/zenodo.25586914) · [Zenodo record](https://zenodo.org/records/25661344)

**Keywords:** monetary risk measures, ambiguity-averse MDP, robust MDP, stationary optimality, translation invariance, non-rectangular uncertainty set, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In ambiguity-averse Markov decision processes (MDPs) with independent transition laws of compact convex support (L_(c)^(∞)), Benyamine, Grand-Clément, Petrik, Jordan, and Durmus (arXiv:2612.31397v1, NeurIPS 2026) proved that under law-invariance, monotonicity, non-expansiveness, normalization, and either left- or right-continuity at constants, only ess inf and ess sup admit uniformly optimal policies (Theorem 4.9, p. 7), and no risk measure outside them satisfying either one-sided continuity admits even a μ-dependent optimal Markovian policy in general (Corollary 4.10, p. 8). Here we replace the continuity hypotheses with translation invariance (monetary risk measures ρ: L_(c)^(∞) → ℝ) and obtain two exact characterizations together with an elementary robust-MDP separating example. First, for every c > 0, the shifted-range monetary risk measure ρ_(c)(X) = max (ess inf X, ess sup X − c) fails both left- and right-continuity at constants (witnessed inside L_(c)^(∞) by X_(n) = −K(1 − nU)⁺ and Y_(n) = K(1 − nU)⁺ for K > c, U ∼ Unif [0, 1]), yet for every initial distribution μ either π_(inf) or π_(sup) is optimal. Thus the continuity hypothesis in Corollary 4.10 cannot be dropped. Because ρ_(c) is built directly from ess inf and ess sup, it serves as a sharpness witness for Corollary 4.10 rather than a “non-trivial” risk measure answering Section 5 (p. 9). Second, using a domain-safe proof that stays strictly inside L_(c)^(∞) (replacing two-point laws by scaled-Beta approximations and defining g(t):= ρ(Unif [0, t])), we prove that for monetary ρ, μ-dependent stationary optimality holds across all s-product ambiguity-averse MDPs if and only if ρ ∈ {ess inf, ess sup } ∪ {ρ_(c): c > 0}, while a 4-state sa-product counterexample (2c versus 9c/4) rules out uniform optimality for every ρ_(c), so Theorem 4.9 holds for monetary ρ without continuity. Third, we record an elementary non-s-rectangular, non-component-wise-s-rectangular robust MDP class (uncertainty confined to t = 0), witnessed by 𝒫_(hedge) (2/3 versus 1), which is trajectory-wise s-rectangular and admits μ-dependent optimal stationary policies for every μ. We also distinguish our monetary MDP characterization from the dynamic-programming treatment of epistemic uncertainty in arXiv:2602.03381v2 (Theorem 4.4, p. 7). Verification scripts include an independent exact-maximum checker (74/74 checks PASS; 3/3 mutations exit 1) and bit-identical Python/C99 replay scripts (with scope limitations disclosed).

Open question. First, removing translation invariance—requiring only law-invariance, monotonicity, non-expansiveness, constant normalization (ρ(d) = d for every constant d ∈ ℝ), non-translation-invariance, and failure of both left- and right-continuity at constants—to determine whether any such non-monetary risk measure outside {ess inf, ess sup } satisfies Conditions 1 or 2 remains open. (Without full constant normalization, the degenerate scaling = (1)/(2)ess inf satisfies ρ(0) = 0, law-invariance, … Start here. Run python3 -I -B scripts/check_independent_epistemic_mdp.py to reproduce all 74 exact vertex/kink checks (and --mutate 1|2|3 to confirm failure detection), then test candidate non-translation-invariant Φ(a, b) on the 4-state sa-product …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| continuity-free-classification-monetary-risk-measures-reproduction-1.0.5.zip |  | `a9515cddeac146f89c63f80a94baab203e78646a47dcc34571f853d6ed2d2669` | [Zenodo](https://zenodo.org/records/25661344/files/continuity-free-classification-monetary-risk-measures-reproduction-1.0.5.zip?download=1) |
| Jung_2026_continuity-free-classification-monetary-risk-measures.pdf |  | `dd1d64d63782c5e8dd57a0794755ef01457afac3e46c6ac73795d76209c3adda` | [Zenodo](https://zenodo.org/records/25661344/files/Jung_2026_continuity-free-classification-monetary-risk-measures.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `jordan_2612_31397_epis_mdp_stationary_risk.lean`: `'Jordan261231397.thm16_uncertain_frontier_pointwise_dominance' depends on axioms: [propext, Quot.sound]`
- `verify_jordan_2612_31397.c` (-O0, -O3): `SUMMARY|TOTAL=56|FNV1A_64=b5e0ff4594a3d6ea`
- `check_independent_epistemic_mdp.py` (-ISB, -ISBO): `ALL PASS checks=74 mutate=0`
- `verify_jordan_2612_31397.py` (-ISB, -ISBO): `SUMMARY|TOTAL=56|FNV1A_64=b5e0ff4594a3d6ea`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25661344](https://doi.org/10.5281/zenodo.25661344) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25641199](https://doi.org/10.5281/zenodo.25641199) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25628579](https://doi.org/10.5281/zenodo.25628579) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618108](https://doi.org/10.5281/zenodo.25618108) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25609922](https://doi.org/10.5281/zenodo.25609922) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25586915](https://doi.org/10.5281/zenodo.25586915) |

## Cite

```bibtex
@misc{jung25586914,
  author = {Jung, Henry Chan},
  title = {Continuity-Free Classification of Monetary Risk Measures and an Elementary Non-Rectangular Robust MDP Class},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25661344}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
