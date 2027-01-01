# Sharp Phase Transitions, Whitened Virtual-Gram Transfer, and Singular-Phase Clark Compression for Multi-Mode Cauchy–Pick Kernels

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25871666](https://doi.org/10.5281/zenodo.25871666) · [All versions: 10.5281/zenodo.25406451](https://doi.org/10.5281/zenodo.25406451) · [Zenodo record](https://zenodo.org/records/25871666)

**Keywords:** Cauchy-Pick kernel, Clark compression, Markovian embedding, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT, Cauchy--Pick kernel, nonequilibrium Markovian embedding, re-entrant phase transition, virtual Gram transfer, Lean~4 formal verification

## Abstract

We study positive semidefiniteness and negative-inertia budgets for symmetrized Pick–Cauchy kernels K_(ij) = (F(x_(i)) + F(x_(j)))/(x_(i) + x_(j)) on distinct decay rates x₁, …, x_(n) ∈ [2, 15] from nonequilibrium Markovian embeddings. Across three modules, exact rational Python replay totals 7,266/7,266 checks; pure Init Lean 4 (44 public theorem declarations, zero sorryAx) certifies the integer-arithmetic core lemmas only, while operator-theoretic links remain in prose. First, for F(x) = x²(x + a)/D(x)² with D(x) = x² + (e + e²)x + (e² + e³ + δe⁴), no n ≥ 16 distinct nodes yield a PSD kernel on e ∈ [0, 1/5]. Explicit 15-node SPD witnesses at e ∈ {1/1000, 1/100, 1/20, 2/25} (both δ) and e = 1/5 (δ = 0) establish sharp cardinality 16 at those values; for δ = 1, every 15-node array fails PSD across e ∈ [97/1000, 1/5] (Bernstein-certified) with 14-node SPD witnesses at four points, leaving full continuum sharpness (and e = 0) open. Second, an exact Hardy second-moment symbol and SOS bounds reduce k = 1, …, 8 node budgets by 32.1%–34.7% (N = 55–601). Third, singular-phase Clark decoupling (α_(*) = (−1)^(n + d)) halves codimension deficit across 70/70 tested configurations and tightens the (e, h) = (1, 2), k = 8 budget to 134.

Open question. For δ = 1 in Theorem (in the paper), can a sharper multi-term Cauchy–Blaschke witness close the remaining transition strip e ∈ (0.080710, 0.097) down to the confluent crossover bracket e_(*)(δ = 1)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_sharp-phase-transitions-whitened-virtual-gram.pdf](Jung_2026_sharp-phase-transitions-whitened-virtual-gram.pdf) | 103,036 | `2ab47344b02e15bdc6c050e77c0a5e5ca2c1dcbe637daeb34efb7dbc9d5713a3` | [Zenodo](https://zenodo.org/records/25871666/files/Jung_2026_sharp-phase-transitions-whitened-virtual-gram.pdf?download=1) |
| sharp-phase-transitions-whitened-virtual-gram-reproduction-1.0.1.zip | 144,824 | `ab9ea23017d79b76dce4454854c15e11750f2e22ac0ef8b68f6faafda0026fa0` | [Zenodo](https://zenodo.org/records/25871666/files/sharp-phase-transitions-whitened-virtual-gram-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `SharpPairBlindObstructionPhaseDiagram.lean`, `SingularPhaseEvenOddClarkCompression.lean`, `WhitenedLocalizedVirtualGramTransfer.lean`, `main.tex`, `verify_sharp_pair_blind_obstruction_phase_diagram.py`, `verify_singular_phase_even_odd_clark_compression.py`, `verify_whitened_localized_virtual_gram_transfer.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SharpPairBlindObstructionPhaseDiagram.lean`: `'SharpPairBlindObstruction.thm_bernstein_neg_lifting' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `SingularPhaseEvenOddClarkCompression.lean`: `'SingularPhaseClarkCompression.budget_strict_improvements' does not depend on any axioms`
- `WhitenedLocalizedVirtualGramTransfer.lean`: `'WhitenedLocalizedVirtualGram.thm_k1_exact_budget_55_certificate' does not depend on any axioms`
- `verify_sharp_pair_blind_obstruction_phase_diagram.py` (-ISB, -ISBO): `TOTAL_EXACT_CHECKS: 6424 / 6424 PASS`
- `verify_singular_phase_even_odd_clark_compression.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`
- `verify_whitened_localized_virtual_gram_transfer.py` (-ISB, -ISBO): `VERIFICATION_STATUS=PASS checks=92 expected=92 prior_N=[81,128,302,378,551,902] new_N=[55,86,200,247,364,601] prior_pivo`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25871666](https://doi.org/10.5281/zenodo.25871666) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406452](https://doi.org/10.5281/zenodo.25406452) |

## Cite

```bibtex
@misc{jung25406451,
  author = {Jung, Henry Chan},
  title = {Sharp Phase Transitions, Whitened Virtual-Gram Transfer, and Singular-Phase Clark Compression for Multi-Mode Cauchy–Pick Kernels},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25871666}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
