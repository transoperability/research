# Exact Piecewise Feasibility Floor and Complete 1,230-Point Classification for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25420735](https://doi.org/10.5281/zenodo.25420735) · [All versions: 10.5281/zenodo.25420734](https://doi.org/10.5281/zenodo.25420734) · [Zenodo record](https://zenodo.org/records/25420735)

**Keywords:** mean-MAD-variance, feasibility floor, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Following the exact polynomial equivalence between the left-clipped dual handoff Q(−L) = 0 and the contact guard D = S_(L)², one structural question remained open: what extremal law governs the unpinned points inside the left-clipped pocket with v < v_(2pt)^(L) and D > S_(L)² (specifically at L=(1)/(5), d=(4)/(15))? We resolve this question completely and unconditionally: those points are mathematically empty. Applying Cauchy–Schwarz separately to the negative and positive parts of Y = X − μ ∈ [−L, R] yields the exact piecewise global feasibility floor v_feas^min(L,d) = cases d^2, & d ≤ min(L,R),[1pt] (L^2 d)/(2L - d) = (d^2)/(4p_L(1-p_L)), & d > L,[3pt] (R^2 d)/(2R - d) = (d^2)/(4q_R(1-q_R)), & d > R, caseswith p_(L) = d/(2L) and q_(R) = d/(2R). Whenever d > L, the excess floor v_(2pt)^(L) − d² = d(d − L)²/(2L − d) > 0 is strictly positive, so no distribution on [0, 1] realizes any variance in [d², v_(2pt)^(L)). Across the canonical five-mean, six-MAD, 41-variance sweep (1,230 points), exactly 89 points are provably infeasible (49 below v_(2pt)^(L) and 40 below v_(2pt)^(R)), all 7 points j = 0, …, 6 at({1}{5},{4}{15}) are empty, and all 21/21 feasible left-clipped pocket points are certified by the exact cubic dual (Q(−L) ≥ 0, p₁, p₂ > 0, p₃ ≥ 0, 0 < y₂ < R). This closes the 1,230-point ledger at 100% (1,141 feasible + 89 infeasible), verified in pure exact-rational arithmetic using only fractions.Fraction and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-piecewise-feasibility-floor-complete-1-reproduction-1.0.0.zip | 177,367 | `daed64ad7f8c7c4bf9bbd3fc0fe5f4f0e0e4ecbbfe683e6b834dc98b238f2915` | [Zenodo](https://zenodo.org/records/25420735/files/exact-piecewise-feasibility-floor-complete-1-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-piecewise-feasibility-floor-complete-1.pdf](Jung_2026_exact-piecewise-feasibility-floor-complete-1.pdf) | 145,468 | `71cb374462556d8c110797eee680357c745c9ceccc36ac0d4e6d6274e661b04f` | [Zenodo](https://zenodo.org/records/25420735/files/Jung_2026_exact-piecewise-feasibility-floor-complete-1.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_feasfloor.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_feasfloor.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25420735](https://doi.org/10.5281/zenodo.25420735) |

## Cite

```bibtex
@misc{jung25420734,
  author = {Jung, Henry Chan},
  title = {Exact Piecewise Feasibility Floor and Complete 1,230-Point Classification for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25420735}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
