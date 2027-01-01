# Exact Piecewise Feasibility Floor and Complete 1,230-Point Classification for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25876141](https://doi.org/10.5281/zenodo.25876141) · [All versions: 10.5281/zenodo.25420734](https://doi.org/10.5281/zenodo.25420734) · [Zenodo record](https://zenodo.org/records/25876141)

**Keywords:** mean-MAD-variance, feasibility floor, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Following the exact polynomial equivalence between the left-clipped dual handoff Q(−L) = 0 and the contact guard D = S_(L)², one structural question remained open: what extremal law governs the unpinned points inside the left-clipped pocket with v < v_(2pt)^(L) and D > S_(L)² (specifically at L=(1)/(5), d=(4)/(15))? We resolve this unconditionally: those points are mathematically empty. The exact piecewise feasible variance interval [v_(feas)^(min)(L, d), d/2] on [0, 1] was established in; here we supply a self-contained one-paragraph proof via separate Cauchy–Schwarz bounds on the negative and positive parts of Y = X − μ ∈ [−L, R], derive the explicit excess-floor identity v_(2pt)^(L) − d² = d(d − L)²/(2L − d) > 0 for d > L (and symmetrically for d > R), and audit the canonical five-mean, six-MAD, 41-variance sweep (1,230 entries: 1,190 distinct (L, d, v) triples plus 40 repeated entries at (L,r)=((3)/(5),(5)/(6))). Exactly 89 entries are provably infeasible (49 below v_(2pt)^(L), 40 below v_(2pt)^(R)), all 7 entries j = 0, …, 6 at ((1)/(5),(4)/(15)) are empty, and all 21/21 feasible left-clipped pocket points are dual-certified (Q(−L) ≥ 0). Every claim is verified in pure exact-rational arithmetic using only fractions.Fraction and sys.

Open question. Exact rational bounds on the 300 BELOW_EDGE_INTERIOR_2PT points: Re-indexing the variance sweep uniformly on the exact feasible domain [v_(feas)^(min)(L, d), v_(2pt)^(R)] and certifying exact minimal-denominator brackets for the interior two-point branch {μ − a^(∘), μ + b^(∘)} remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-piecewise-feasibility-floor-complete-1-reproduction-1.0.1.zip | 188,164 | `9f527772a41745e3ea35b3fcf10f4d4c3449225c0ec8f68fc670971361fddfd1` | [Zenodo](https://zenodo.org/records/25876141/files/exact-piecewise-feasibility-floor-complete-1-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-piecewise-feasibility-floor-complete-1.pdf](Jung_2026_exact-piecewise-feasibility-floor-complete-1.pdf) | 153,421 | `815cc823348d7c2d50f8be58e42ecd56aa55196b3c95621fbf5b6fb96851e4eb` | [Zenodo](https://zenodo.org/records/25876141/files/Jung_2026_exact-piecewise-feasibility-floor-complete-1.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_feasfloor.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_feasfloor.py` (-ISB, -ISBO): `SUMMARY PASSED=10 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25876141](https://doi.org/10.5281/zenodo.25876141) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25420735](https://doi.org/10.5281/zenodo.25420735) |

## Cite

```bibtex
@misc{jung25420734,
  author = {Jung, Henry Chan},
  title = {Exact Piecewise Feasibility Floor and Complete 1,230-Point Classification for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876141}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
