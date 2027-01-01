# Low-Frequency Thickness Inequality and Cutoff Propagator Identities for Piecewise Constant-Gradient Alfvén Wave Layers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25668277](https://doi.org/10.5281/zenodo.25668277) · [All versions: 10.5281/zenodo.25622578](https://doi.org/10.5281/zenodo.25622578) · [Zenodo record](https://zenodo.org/records/25668277)

**Keywords:** Alfven waves, stratified solar atmosphere, transfer matrix, cutoff frequency, transmission coefficient, Chebyshev polynomials, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Lee, Chae, and Kang (arXiv:2612.37688v1, accepted in Solar Physics) formulate a multi-layer transfer-matrix model for linear one-dimensional Alfvén wave transmission through piecewise constant-gradient static atmospheres, building on Velli (1993) and Chae and Lee (2023). In this note we record four exact model-internal identities and an explicit cutoff-regularized rewriting of their layer propagator. In Proposition, we prove that the low-frequency transmission limit 𝒯₀ satisfies 𝒯₀ = sech²(τ_(net)) ≥ sech²(τ_(tot)), where _net = (1)/(2)|(v_A,N/v_A,0)| and _tot = ∑_j=0^N-1Δ_j, with equality if and only if the interface speed sequence (v_(A, 0), …, v_(A, N)) is monotone; for the quiet-Sun FAL-C and plage FAL-P profiles in Table 1 of Lee, Chae, and Kang, sech²(2.35) = 0.0357 and sech²(2.15) = 0.0528 are numerically close to their reported low-frequency limits 0.035 and 0.053. In Proposition, rewriting their state propagator P_(j) = A_(j)(s_(j + 1))A_(j)(s_(j))⁻¹ explicitly eliminates the removable det A_(j)(τ) = 2(1 − q_(j)²) = 0 singularity of their interface matrix M_(j) = A_(j + 1)⁻¹A_(j) at a layer cutoff ω = |ω_(c, j)| and yields a closed form for the symmetric two-layer tent profile at its shared cutoff: 𝒯_(tent)(|ω_(c)|) = 1/(1 + 4τ⁴). In Proposition, we extend this by Cayley–Hamilton iteration to a 2m-layer alternating tent stack at the shared cutoff, obtaining 𝒯_(2m)(|ω_(c)|) = 1/[1 + 4τ⁴U_(m − 1)(1 − 2τ²)²] for every m ≥ 1, which preserves the O(τ⁴) leading reflection order (4m²τ⁴ + O(τ⁶)) and exhibits m − 1 exact perfect-transmission resonances at τ = sin (kπ/(2m)) (k = 1, …, m − 1). In Proposition, for an arbitrary N-layer stack sharing a common cutoff |ω_(c)| with gradient signs s_(j)^(sgn) ∈ {+1, −1} and thicknesses τ_(j), we prove via a conjugation symmetry that 1/𝒯(|ω_(c)|) − 1 = η² + O((max_(j)τ_(j))⁴) for fixed N, where η = ∑_(j)s_(j)^(sgn)τ_(j) (so O(τ²) reflection cancels if and only if η = 0), and for an unequal two-layer tent we obtain the exact law 𝒯(|ω_(c)|) = 1/[1 + (τ₁ − τ₂)² + 4τ₁²τ₂²]. All results are restricted to the linear one-dimensional static piecewise constant-gradient model without nonlinearities or dissipation, and make no claim regarding observational coronal heating or elemental fractionation.

Open question. For an N-layer profile with a single interior speed reversal and arbitrary layer cutoffs ω_(c, j), what is the sharpest finite-frequency lower bound on 𝒯(ω) in terms of τ_(net) and τ_(tot)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| alfven-layer-transmission-identities-reproduction-1.0.2.zip |  | `ab81902b636cfce74edaafbb3824e9ed23b6073f509b3bca295adc42bb106101` | [Zenodo](https://zenodo.org/records/25668277/files/alfven-layer-transmission-identities-reproduction-1.0.2.zip?download=1) |
| Jung_2026_alfven-layer-transmission-identities.pdf |  | `16ac2d56e63f7c02756b7bd112716418b6fcdb3d3944fdf2f213097f143f6e5c` | [Zenodo](https://zenodo.org/records/25668277/files/Jung_2026_alfven-layer-transmission-identities.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`AlfvenSL2.lean`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_alfven.py`, `main.tex`, `raw`, `verify_alfven_sl2_gates.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AlfvenSL2.lean`: `'AlfvenSL2.thm3_benchmarks_and_nonmonotonic_telescoping' does not depend on any axioms`
- `check_independent_alfven.py` (-ISB, -ISBO): `SUMMARY: ALL PASS`
- `verify_alfven_sl2_gates.py` (-ISB, -ISBO): `PROSE_LOCK_GATES=18/18`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25668277](https://doi.org/10.5281/zenodo.25668277) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25653465](https://doi.org/10.5281/zenodo.25653465) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622579](https://doi.org/10.5281/zenodo.25622579) |

## Cite

```bibtex
@misc{jung25622578,
  author = {Jung, Henry Chan},
  title = {Low-Frequency Thickness Inequality and Cutoff Propagator Identities for Piecewise Constant-Gradient Alfvén Wave Layers},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668277}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
