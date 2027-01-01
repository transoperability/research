# Linear-in-δ Decay of Complete-Row Total Variation for the Implication Gate on the Noisy Two-Dimensional Grid

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-30 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25765045](https://doi.org/10.5281/zenodo.25765045) · [All versions: 10.5281/zenodo.25559056](https://doi.org/10.5281/zenodo.25559056) · [Zenodo record](https://zenodo.org/records/25765045)

**Keywords:** broadcasting on noisy grids, total variation decay, path coupling, Bernstein polynomials, implication gate, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact small-noise scaling order of the complete-row total-variation decay rate for the asymmetric implication gate on the noisy two-dimensional directed triangular grid with edge noise BSC(δ), δ ∈ (0, 1/2), and identity one-parent boundary vertices (the model of Fritschek and Schaefer, arXiv:2612.34641v1). Using a multiplicative path-metric contraction built from the three-site interior weight family w_(δ) ∈ {6δ, 2 + 3δ, 4} together with a decoupled two-tier boundary weighting M₀(δ) = 8/δ² on outer boundary sites and M₁(δ) = 4/δ on adjacent inner sites, we prove that for every gate in the implication orbit {x ⇒ y, y ⇒ x, x ∧ ¬y, ¬x ∧ y}, all depths k ≥ 0, and all δ ∈ (0, 1/2), (1-2δ)^k ≤ Δ_k ≤ (8+4δ+2δ^2)/(3δ^3(1-δ)^4) (1-δ)^k.Consequently,-(1-δ) ≤ liminf_{k→∞}(-{1}{k}Δ_k) ≤ limsup_{k→∞}(-{1}{k}Δ_k) ≤ -(1-2δ), so the exponential decay rate scales strictly linearly as Θ(δ) as δ ↓ 0 (between δ + O(δ²) and 2δ + O(δ²)). The interior contraction constant c = 1 is sharp for this weight family. This advances the linear-in-δ scaling question for implication beyond the 1 − 2δ² bound of Fritschek and Schaefer (whose full text remains to be checked for exact section/question numbering and weight-family provenance), while leaving the corresponding small-noise scaling for NAND/NOR, existence of the limit and closing the constant gap between δ and 2δ, vertex-varying gates, and dimension d ≥ 3 open. All algebraic inequalities are certified via exact non-negative integer Bernstein decompositions (with an accompanying Lean 4 source and dual-mode exact rational Python/ISO C99 verifiers), and complete-row distributions are evolved in IEEE-754 double precision up to depth k = 11 with no bound violation at tolerance 10⁻¹².

Open question. Small-noise scaling for NAND/NOR. Determine whether the complete-row total-variation decay rate for NAND (and its complement NOR) on the noisy two-dimensional triangular grid also scales linearly as Θ(δ) as δ ↓ 0. As noted in the abstract of [cited in the paper], the 1 − δ² bound is reported sharp within the class of uniformly bounded u-only cyclic Lyapunov potentials, suggesting that proving a linear rate requires a different potential. Because the alternating pair potential Φ in Section 3 …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| linear-decay-complete-row-total-variation-reproduction-1.0.5.zip |  | `57f94d4f225d7df2fd5d75f47c48c6e269f6057db31847f4203c2306706b45e4` | [Zenodo](https://zenodo.org/records/25765045/files/linear-decay-complete-row-total-variation-reproduction-1.0.5.zip?download=1) |
| Jung_2026_linear-decay-complete-row-total-variation.pdf |  | `2d6f84f2e94c26c0f8588cd9d52f25d34b54202a1deb84267ae12c36c5e18fcc` | [Zenodo](https://zenodo.org/records/25765045/files/Jung_2026_linear-decay-complete-row-total-variation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `data`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_implication_linear_decay_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `implication_linear_decay_proof.lean`: ` Quot.sound]`
- `ast_audit.py` (-IB, -IBO): `AST_AUDIT_STATUS=PASS`
- `exact_tv_grid_check.py` (-IB, -IBO): `delta=0.45 C=4.0795e+02 TV1=0.100000 TV5=0.000015 TV11=0.000000 rate11=2.2617 rate11/delta=5.026`
- `verify_implication_linear_decay_exact.py` (-IB, -IBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25765045](https://doi.org/10.5281/zenodo.25765045) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25638012](https://doi.org/10.5281/zenodo.25638012) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25622384](https://doi.org/10.5281/zenodo.25622384) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617567](https://doi.org/10.5281/zenodo.25617567) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25607773](https://doi.org/10.5281/zenodo.25607773) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25559057](https://doi.org/10.5281/zenodo.25559057) |

## Cite

```bibtex
@misc{jung25559056,
  author = {Jung, Henry Chan},
  title = {Linear-in-δ Decay of Complete-Row Total Variation for the Implication Gate on the Noisy Two-Dimensional Grid},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25765045}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
