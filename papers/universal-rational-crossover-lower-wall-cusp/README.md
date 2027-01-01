# Universal Rational Crossover, Lower-Wall Cusp Impossibility, and Dual-Vanishing Width Envelope for Bounded Third Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-23 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25545526](https://doi.org/10.5281/zenodo.25545526) · [All versions: 10.5281/zenodo.25426956](https://doi.org/10.5281/zenodo.25426956) · [Zenodo record](https://zenodo.org/records/25545526)

**Keywords:** third central moment, mean absolute deviation, dual certificate, rational crossover, width envelope, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let Y = X − μ ∈ [−L, R] with L ∈ (0, 1), R = 1 − L, 𝔼[Y] = 0, mean absolute deviation d = 𝔼|Y| ∈ (0, 2LR], and variance v = 𝔼[Y²] ∈ [v_(min)(L, d), d/2]. In the predecessor study [15], the global one-parameter piecewise-quadratic kink-contact width envelope W_(kc)(L, d, v) = U_(kc)(L, d, v) + U_(kc)(R, d, v) was proved to satisfy the mean-free cancellation law W_(kc)(L, d, v) = (2v/d)(d − 2v) ≤ d/4 ≤ 1/8 on the high-variance region v ≥ max (L, R)d/4, vanishing linearly at the upper variance wall v = d/2 but, for d < 1/2, remaining strictly positive at the lower variance wall v = d². This revised note (version 1.0.3, incorporating post-release review corrections) establishes three exact rational results and carefully separates upper bounds from two-point lower widths. First, we prove a Lower-Wall Cusp Impossibility Theorem: along the two-point family Y_(δ) ∈ {−d/(1 − 2δ), + d/(1 + 2δ)}, the moment ratio satisfies 𝔼[Y_(δ)³]²/(v(δ) − d²) = 4d⁴/(1 − 4δ²)³ ≥ 4d⁴, so any valid width upper bound vanishing at v = d² must exhibit an (√(v-d^2)) Hölder-1/2 cusp, and double-tangency at ±d is algebraically inconsistent for any fixed certificate ϕ(y) = c₀ + c₁y + c₂|y|+c₃y². Second, on the high-variance region v ≥ max (L, R)d/4, comparing W_(kc)² against the squared two-point radical width 4B_(rad)(d, v)² = 16v³(v − d²)/d² cancels 4v² identically, yielding the universal mean-free rational crossover v^(*)(d) = d/(4(1 − d)), which satisfies v^(*)(d) ≥ max (L, R)d/4 and d² ≤ v^(*)(d) ≤ d/2, with exact crossover value W_(kc)(L, d, v^(*)(d)) = 2B_(rad)(d, v^(*)(d)) = d(1 − 2d)/(4(1 − d)²) ≤ 1/16 (peak 1/16 at d = 1/3, v^(*) = 1/8). Third, because 2B_(rad) is a lower bound on u − ℓ whenever both mirror two-point laws lie in [−L, R] and not an upper envelope (even on the symmetric slice L = R = 1/2 below v^(*)(d)), the mean-free hybrid min {W_(kc), 2B_(rad)} is treated strictly as a comparison function (≤ W_(kc)) rather than a valid width bound; constructing a valid dual-vanishing upper bound remains open. All identities, witnesses, exact three-point counterexamples at (L, R, d) = (1/5, 4/5, 4/75) and (L, d, v) = (1/2, 1/10, 1/75), and feasibility caveats are verified in pure rational arithmetic with zero floating-point literals, zero radicals, and exit code 2 on perturbed negative tests.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-rational-crossover-lower-wall-cusp.pdf |  | `8080370bde26d4551ff028d635b32560371314a0ac23e6eef8c1298f640285bc` | [Zenodo](https://zenodo.org/records/25545526/files/Jung_2026_universal-rational-crossover-lower-wall-cusp.pdf?download=1) |
| universal-rational-crossover-lower-wall-cusp-reproduction-1.0.3.zip |  | `45143c28dac6405dab99d93c17bb31ea7f6986ae7a4b9245fcafd11dfd394633` | [Zenodo](https://zenodo.org/records/25545526/files/universal-rational-crossover-lower-wall-cusp-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_dual_vanishing.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_dual_vanishing.py` (-ISB, -ISBO): `PASSED=20 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25545526](https://doi.org/10.5281/zenodo.25545526) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25510390](https://doi.org/10.5281/zenodo.25510390) |
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25427507](https://doi.org/10.5281/zenodo.25427507) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25426957](https://doi.org/10.5281/zenodo.25426957) |

## Cite

```bibtex
@misc{jung25426956,
  author = {Jung, Henry Chan},
  title = {Universal Rational Crossover, Lower-Wall Cusp Impossibility, and Dual-Vanishing Width Envelope for Bounded Third Central Moments},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25545526}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
