# When does sequential self-correction beat independent retries? An absorbing-chain answer

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25606131](https://doi.org/10.5281/zenodo.25606131) · [All versions: 10.5281/zenodo.25524055](https://doi.org/10.5281/zenodo.25524055) · [Zenodo record](https://zenodo.org/records/25606131)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, when does sequential self-correction, independent retries, absorbing-chain answer

## Abstract

When a model generates a candidate answer, checks it with a verifier, and either accepts it or tries again, two mechanisms compete: discarding the draft and sampling an independent retry, or refining the draft sequentially. Empirical frameworks such as ReVISE (Lee et al., ICML 2025, arXiv:) demonstrate gains from sequential verify-then-refine loops and confidence-weighted voting, while classical absorbing Markov chain theory (Kemeny and Snell, 1976; first edition 1960) gives the exact absorption probabilities of finite-state loops. We analyze a five-parameter absorbing Markov chain with fixed base accuracy p, verifier true-positive rate α, false-positive rate β, correct-state retention probability r₁₁, and error-recovery probability r₀₁. We prove a closed form for the limiting accuracy A_(∞) that reduces identically to the independent-retry ceiling p_(ver) = pα/(pα + (1 − p)β) when r₀₁ = r₁₁ = p, establish an exact threshold dominance criterion A_(∞) > p_(ver) ⇔ A₂ − A₁ > p(1 − p)(α − β) (equivalently A₂ > A_(ind)(2)) with a closed-form gap, showing that a finite chain can pass p_(ver) already at horizon T = 3 (161/200 > 4/5), and prove three counterexamples: permanent accuracy loss despite α > β (9/14 < 3/4), a non-monotone dip followed by recovery (143/200 → 62/77), and strict gain under a zero-signal verifier α = β (10/21 > 1/3). We also prove that repeated AND-verification with a shared blind spot (ρ > 0) collapses to 0 whenever α < 1 (for p = 1/2, ρ = 1/4, α_(vis) = 1/5, α = 9/10, peaking at 81/109 at k = 2 before falling below 1/2 at k = 14), give exact optimal verifier-count budgets for repeated AND-verification, derive a finite-horizon telescoping identity comparing time-varying refinement against matched retries with a globally certified stopping horizon (T^(*) = 4, 5255/8192), and give exact reversal thresholds for confidence-weighted voting at N = 2 and N = 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| absorbing-chain-refinement-reproduction-1.0.4.zip |  | `f4aa57db308a2d02bd7afcdd5be00967397471785d9a9f8a7cfc59650b0c839f` | [Zenodo](https://zenodo.org/records/25606131/files/absorbing-chain-refinement-reproduction-1.0.4.zip?download=1) |
| Jung_2026_absorbing-chain-refinement.pdf |  | `56ca8de1ca118629350d997b17698f2f6c5b55aa678873c9bb75285b1105e90a` | [Zenodo](https://zenodo.org/records/25606131/files/Jung_2026_absorbing-chain-refinement.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `raw`, `verify_absorbing_chain.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_absorbing_chain.py` (-ISB, -ISBO): `SUMMARY PASSED=26 FAILED=0 MUTATE=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25606131](https://doi.org/10.5281/zenodo.25606131) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25579877](https://doi.org/10.5281/zenodo.25579877) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25555216](https://doi.org/10.5281/zenodo.25555216) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25546407](https://doi.org/10.5281/zenodo.25546407) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25524056](https://doi.org/10.5281/zenodo.25524056) |

## Cite

```bibtex
@misc{jung25524055,
  author = {Jung, Henry Chan},
  title = {When does sequential self-correction beat independent retries? An absorbing-chain answer},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25606131}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
