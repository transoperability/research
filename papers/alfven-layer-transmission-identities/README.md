# Low-Frequency Thickness Inequality and Cutoff Propagator Identities for Piecewise Constant-Gradient Alfvén Wave Layers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25622579](https://doi.org/10.5281/zenodo.25622579) · [All versions: 10.5281/zenodo.25622578](https://doi.org/10.5281/zenodo.25622578) · [Zenodo record](https://zenodo.org/records/25622579)

**Keywords:** Alfven waves, stratified solar atmosphere, transfer matrix, cutoff frequency, transmission coefficient, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Lee, Chae, and Kang (arXiv:2612.37688v1, accepted in Solar Physics) formulate a multi-layer transfer-matrix model for linear one-dimensional Alfvén wave transmission through piecewise constant-gradient static atmospheres, building on Velli (1993) and Chae and Lee (2023). In this note we record two exact model-internal identities and an explicit cutoff-regularized rewriting of their layer propagator. In Proposition, we prove that the low-frequency transmission limit 𝒯₀ satisfies 𝒯₀ = sech²(τ_(net)) ≥ sech²(τ_(tot)), where _net = (1)/(2)|(v_A,N/v_A,0)| and _tot = ∑_j=0^N-1Δ_j, with equality if and only if the interface speed sequence (v_(A, 0), …, v_(A, N)) is monotone; for the quiet-Sun FAL-C and plage FAL-P profiles in Table 1 of Lee, Chae, and Kang, sech²(2.35) = 0.0357 and sech²(2.15) = 0.0528 match their reported low-frequency limits 0.035 and 0.053. In Proposition, rewriting their state propagator P_(j) = A_(j)(s_(j + 1))A_(j)(s_(j))⁻¹ explicitly eliminates the removable det A_(j)(τ) = 2(1 − q_(j)²) = 0 singularity of their interface matrix M_(j) = A_(j + 1)⁻¹A_(j) at a layer cutoff ω = |ω_(c, j)| and yields a closed form for the symmetric two-layer tent profile at its shared cutoff: 𝒯_(tent)(|ω_(c)|) = 1/(1 + 4τ⁴). All results are restricted to the linear one-dimensional static piecewise constant-gradient model without nonlinearities or dissipation, and make no claim regarding observational coronal heating or elemental fractionation.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| alfven-layer-transmission-identities-reproduction-1.0.0.zip | 174,227 | `0314c5f0892934a9bb18d3616b0879ac60dd2f773cc855c0bd45f8002c5a429b` | [Zenodo](https://zenodo.org/records/25622579/files/alfven-layer-transmission-identities-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_alfven-layer-transmission-identities.pdf](Jung_2026_alfven-layer-transmission-identities.pdf) | 128,680 | `92cb43ed4740c4f7210961a8b4181bae94641eca970611473e356d1f573e9851` | [Zenodo](https://zenodo.org/records/25622579/files/Jung_2026_alfven-layer-transmission-identities.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`AlfvenSL2.lean`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_alfven.py`, `main.tex`, `raw`, `verify_alfven_sl2_gates.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AlfvenSL2.lean`: `'AlfvenSL2.thm3_benchmarks_and_nonmonotonic_telescoping' does not depend on any axioms`
- `check_independent_alfven.py` (-ISB, -ISBO): `SUMMARY: ALL PASS`
- `verify_alfven_sl2_gates.py` (-ISB, -ISBO): `PROSE_LOCK_GATES=16/16`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622579](https://doi.org/10.5281/zenodo.25622579) |

## Cite

```bibtex
@misc{jung25622578,
  author = {Jung, Henry Chan},
  title = {Low-Frequency Thickness Inequality and Cutoff Propagator Identities for Piecewise Constant-Gradient Alfvén Wave Layers},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25622579}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
