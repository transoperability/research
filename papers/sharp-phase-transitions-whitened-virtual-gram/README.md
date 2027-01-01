# Sharp Phase Transitions, Whitened Virtual-Gram Transfer, and Singular-Phase Clark Compression for Multi-Mode Cauchy-Pick Kernels

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25406452](https://doi.org/10.5281/zenodo.25406452) · [All versions: 10.5281/zenodo.25406451](https://doi.org/10.5281/zenodo.25406451) · [Zenodo record](https://zenodo.org/records/25406452)

**Keywords:** Cauchy-Pick kernel, Clark compression, Markovian embedding, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT, Cauchy--Pick kernel, nonequilibrium Markovian embedding, re-entrant phase transition, virtual Gram transfer, Lean~4 formal verification

## Abstract

When a nonequilibrium system with a resolved Markovian embedding is probed across n distinct decay rates x₁, …, x_(n) ∈ [2, 15], the resulting symmetrized Pick–Cauchy kernel K_(ij) = (F(x_(i)) + F(x_(j)))/(x_(i) + x_(j)) tests whether the multi-mode response can remain positive semidefinite. We establish three coupled exact theorems for this family of kernels, each certified in pure Init Lean 4 (44 Lean 4 theorem declarations total, zero sorryAx, zero Mathlib) and replayed in dual-mode pure Python (7,266/7,266 exact rational checks). First, for the perturbed rational symbol F(x) = x²(x + a)/D(x)² with D(x) = x² + (e + e²)x + (e² + e³ + δe⁴) on e ∈ [0, 1/5], we determine the exact sharp obstruction cardinality: it equals 16 on [0, 1/1000], [0, 1/100], [0, 1/20], and [0, 1/5] for δ = 0, while for δ = 1 it undergoes a re-entrant phase transition 15 → 16 → 15, crossing back to sharp 15 across the entire continuum e ∈ [97/1000, 1/5] (with confluent bracket e_(*)(δ = 1) ∈ (0.080709, 0.080710)). Second, via an exact analytic Hardy second-moment symbol H_(h)(z) and global sum-of-squares bounds on s_(h)(ω) = Re F_(h)(iω), we formulate a whitened localized L²-variance virtual-Gram operator transfer that cuts universal multi-eigenvalue node budgets for k = 1, 2, 3, 4, 5, 8 by 32.1%–34.7% (to N = 55, 86,200,247,364,601). Third, at the singular Clark phase α_(*) = (−1)^(n + d) with even/odd orthogonal decoupling, we halve the total codimension deficit from d = 4 to 2 for even n (3 for odd n), double the universal PSD threshold from T < 1 to T < 2 for all n ≥ 1, e ≥ 1, and tighten the parity-matched universal budget at (e, h) = (1, 2), k = 8 to 134 (within 2 of exact 132). Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT; Cauchy–Pick kernel; nonequilibrium Markovian embedding; re-entrant phase transition; virtual Gram transfer; Clark compression; Lean 4 formal verification.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_sharp-phase-transitions-whitened-virtual-gram.pdf](Jung_2026_sharp-phase-transitions-whitened-virtual-gram.pdf) | 101,991 | `12637ffbfada7a6432b4274e1b4f4c24383908982f47c006dffb74143c7508c8` | [Zenodo](https://zenodo.org/records/25406452/files/Jung_2026_sharp-phase-transitions-whitened-virtual-gram.pdf?download=1) |
| sharp-phase-transitions-whitened-virtual-gram-reproduction-1.0.0.zip | 142,883 | `ff51bcff24f3c89a90ae9c7b7bcf7fd144ba12a609644a737efe31ee36bb8646` | [Zenodo](https://zenodo.org/records/25406452/files/sharp-phase-transitions-whitened-virtual-gram-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `SharpPairBlindObstructionPhaseDiagram.lean`, `SingularPhaseEvenOddClarkCompression.lean`, `WhitenedLocalizedVirtualGramTransfer.lean`, `main.tex`, `verify_sharp_pair_blind_obstruction_phase_diagram.py`, `verify_singular_phase_even_odd_clark_compression.py`, `verify_whitened_localized_virtual_gram_transfer.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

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
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406452](https://doi.org/10.5281/zenodo.25406452) |

## Cite

```bibtex
@misc{jung25406451,
  author = {Jung, Henry Chan},
  title = {Sharp Phase Transitions, Whitened Virtual-Gram Transfer, and Singular-Phase Clark Compression for Multi-Mode Cauchy-Pick Kernels},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25406452}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
