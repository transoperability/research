# Bias shifts, an orthogonal witness and gauge chord identities motivated by exact quantum transducers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25860106](https://doi.org/10.5281/zenodo.25860106) · [All versions: 10.5281/zenodo.25828329](https://doi.org/10.5281/zenodo.25828329) · [Zenodo record](https://zenodo.org/records/25860106)

**Keywords:** quantum algorithms, transducers, purification, gauge symmetry, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on the transducer framework of Belovs, Jeffery, and Yolcu (2024), the space-efficient error reduction of Belovs and Jeffery (2026), and the recent exact-transducer construction of de Hart and Jeffery (arXiv:2612.45088v1 [quant-ph], December 28, 2026), we define and certify six exact structural blocks for quantum transducer purification. First, for a binary separation promise 0 ≤ p₀ < p₁ ≤ 1, an explicit affine bias-shift map on acceptance probabilities centers the midpoint at 1/2 with effective bias shift δ_(eff) = (p₁ − p₀)/(2 + 2|p₁ + p₀ − 1|) ∈ [(p₁ − p₀)/4, (p₁ − p₀)/2], specializing to δ = 1/(4α² − 2) for block-encodings (p₀ = 0, p₁ = 1/α², α ≥ 1). Second, an explicit 4 × 4 witness matrix M(a, b) satisfies M^(⊤)M = 2(a² + b²)I₄; for all real (a, b) with a ≠ 0, its normalized version U(a,b)=M(a,b)/√(2(a^2+b^2)) is orthogonal and attains every continuous p₁ = a²/(2(a² + b²)) ∈ (0, 1/2], showing that the squared entries Ũ(a, b)₀₀² = Ũ(a, b)₀₁² = p₁ ≤ 1/2 coincide for the U₀ = I and U₁ = X readings (the identification with a distinguishing promise is conjectural and not proved here). Third, under the phase-blind auxiliary-oracle / homogeneous (p → q) copier class (distinct from the binary separation promise of Block 1), for gauge subgroups μ_(d)^(N) (d = q − p) we record the midpoint chords η^(*)(d) = |1 − e^(iπ/d)| = 2sin (π/(2d)), with squares computed exactly for d = 1, 2, 3 (η^(*2) = 4, 2, 1). Fourth, for the non-Abelian group S₃, the matrix coefficient s(g) = 2ρ₁₁(g) = (2, −1, −1, −1, 2, −1) of the standard 2-dimensional irrep (explicitly not the character (2, −1, −1, 0, 0, 0)) satisfies 2 ⋅ 72² = 6 ⋅ 12³, giving triple-sum ratio 1/2 (conjectured to equal the squared copying fidelity; analytically 1/d_(ρ) for every real orthogonal irrep of a finite group by Schur orthogonality). Fifth, Abelian group-shift copier (GCOPY_(G)) character checks verify exact multiplicativity and orthogonality for V₄ = ℤ₂ × ℤ₂, ℤ₂³, and ℤ₃². Sixth, monotonicity and level-containment inequalities are verified for the composition bound W_(U) ≤ 4(W_(AA) + cW_(R)(1 + W_(AA))) and truncation bound D ≥ 16cK + 1. We include an explicit verification-scope table separating script-checked identities from analytic claims.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-quantum-transducers-span-full-separation-reproduction-1.0.3.zip | 155,303 | `9aec3a205f34df10d54120c40169e403a387774d9d887c33d037d2c41716189f` | [Zenodo](https://zenodo.org/records/25860106/files/exact-quantum-transducers-span-full-separation-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_exact-quantum-transducers-span-full-separation.pdf](Jung_2026_exact-quantum-transducers-span-full-separation.pdf) | 130,639 | `d4df63bc9ed725852beead3ef1966ec6a8f9186d445186de16e1f0d9240c4147` | [Zenodo](https://zenodo.org/records/25860106/files/Jung_2026_exact-quantum-transducers-span-full-separation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_dehart_jeffery_transducer_purification.c`, `verify_dehart_jeffery_transducer_purification.lean`, `verify_dehart_jeffery_transducer_purification.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_dehart_jeffery_transducer_purification.c` (-O0, -O3): `ALL_6_BLOCKS_PASS DEHART_JEFFERY_2612_45088_EXACT_TRANSDUCER_PURIFICATION`
- `verify_dehart_jeffery_transducer_purification.lean`: `'DeHartJefferyExactTransducerPurification.thm20_abelian_qft_exact_gcopy_identity' does not depend on any axioms`
- `verify_dehart_jeffery_transducer_purification.py` (-ISB, -ISBO): `ALL_6_BLOCKS_PASS DEHART_JEFFERY_2612_45088_EXACT_TRANSDUCER_PURIFICATION`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25860106](https://doi.org/10.5281/zenodo.25860106) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25849925](https://doi.org/10.5281/zenodo.25849925) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25832334](https://doi.org/10.5281/zenodo.25832334) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828330](https://doi.org/10.5281/zenodo.25828330) |

## Cite

```bibtex
@misc{jung25828329,
  author = {Jung, Henry Chan},
  title = {Bias shifts, an orthogonal witness and gauge chord identities motivated by exact quantum transducers},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25860106}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
