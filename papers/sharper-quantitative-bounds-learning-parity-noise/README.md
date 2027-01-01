# Sharper Quantitative Bounds for Learning Parity with Noise Memory Lower Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25866807](https://doi.org/10.5281/zenodo.25866807) · [All versions: 10.5281/zenodo.25857401](https://doi.org/10.5281/zenodo.25857401) · [Zenodo record](https://zenodo.org/records/25866807)

**Keywords:** learning parity with noise, time-space tradeoffs, Chernoff bound, forecast recurrence, sparse parity, Fano inequality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Sherstov and Storozhenko (arXiv:2612.49123v1) establish the optimal Ω(n²/ϵ²) memory lower bound for learning parity with noise (LPN) under the noise convention where the correct label is observed with probability (1 + ϵ)/2 (note: ϵ = 2ϵ_(GKLR) relative to Garg–Kothari–Liu–Raz, arXiv:2107.02320, who use 1/2 + ϵ_(GKLR)). We tighten four internal bounds of their framework with zero extra hypotheses: (i) analyzing pairwise margins directly in the upper-bound maximum-agreement learner yields the exact Chernoff base (ε)=(1+√(1-ε^2))/2 < 1-ε^2/4 ≤ e^-ε^2/4, halving its sample/memory threshold from ⌈16n/ϵ²⌉ to ⌈8n/ϵ²⌉ and achieving an 8ln 2 > 5.5× exponent gain at ϵ = 1 (this applies solely to the upper bound, leaving the lower-bound constant unchanged); (ii) unrolling the affine forecast recurrence gives its exact geometric-series closed form, improving the error coefficient by a factor exceeding max (1, tξ); (iii) replacing factor-5 dilation with sharp factor-4 dilation halves the sparse-parity rectangle-condition ceiling from 50ns to (124)/(5)ns=24.8ns<25ns (transcendental optimum 16α_(opt) ≈ 24.477ns); and (iv) tightening log₂N ≥ (d̄ + log₂k̄)/7 to /5 sharpens the sample bound (for learners with success probability p ≥ 1/2) from 1/(21ϵ²) to 1/(7.3ϵ²) > 1/(8ϵ²), while as N → ∞ at fixed ϵ ∈ (0, 1) Fano’s inequality with BSC capacity dominates the χ² bound if p > p_(*)(ϵ) = C(ϵ)ln 2/ln (1 + ϵ²) ∈ (1/2, 1) and loses if p < p_(*)(ϵ) (with lim_(ϵ → 0)p_(*)(ϵ) = 1/2). All algebraic, rational, and integer-endpoint claims pass deterministically under pure-integer Python (dual-mode) and ISO C99, accompanied by a 22-theorem pure-Init Lean 4.35.0 formalization.

Open question. How many powers of two can be recovered from the 2⁻⁵²n²/ϵ² and 2⁻²⁶n²/ϵ² memory constants in arXiv:2612.49123v1 when Theorems (in the paper) and (in the paper) replace the linear and factor-5 bounds inside the scan-overflow optimization?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_sharper-quantitative-bounds-learning-parity-noise.pdf](Jung_2026_sharper-quantitative-bounds-learning-parity-noise.pdf) | 138,052 | `1884782ab4d779cbcf3afd41a6ede483b27bd48c15df2ae3d3999f6cff1df514` | [Zenodo](https://zenodo.org/records/25866807/files/Jung_2026_sharper-quantitative-bounds-learning-parity-noise.pdf?download=1) |
| sharper-quantitative-bounds-learning-parity-noise-reproduction-1.0.4.zip | 158,534 | `ed0044a3d21a5f6014f6c284fbaba05bdc89963b30ec8474f8b59d6d02474522` | [Zenodo](https://zenodo.org/records/25866807/files/sharper-quantitative-bounds-learning-parity-noise-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `sherstov_2612_49123_lpn_memory_formal.lean`, `verify_sherstov_2612_49123_lpn_memory.c`, `verify_sherstov_2612_49123_lpn_memory.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `sherstov_2612_49123_lpn_memory_formal.lean`: `'Sherstov261249123.thm_22_concrete_rect_boundary_witness' does not depend on any axioms`
- `verify_sherstov_2612_49123_lpn_memory.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_sherstov_2612_49123_lpn_memory.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-01 | [10.5281/zenodo.25866807](https://doi.org/10.5281/zenodo.25866807) |
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25860535](https://doi.org/10.5281/zenodo.25860535) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25858842](https://doi.org/10.5281/zenodo.25858842) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25857402](https://doi.org/10.5281/zenodo.25857402) |

## Cite

```bibtex
@misc{jung25857401,
  author = {Jung, Henry Chan},
  title = {Sharper Quantitative Bounds for Learning Parity with Noise Memory Lower Bounds},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25866807}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
