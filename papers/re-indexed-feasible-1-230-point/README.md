# Re-Indexed Feasible 1,230-Point Sweep and Exact Rational Enclosures for Interior Two-Point Mean-MAD-Variance Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25544855](https://doi.org/10.5281/zenodo.25544855) · [All versions: 10.5281/zenodo.25422086](https://doi.org/10.5281/zenodo.25422086) · [Zenodo record](https://zenodo.org/records/25544855)

**Keywords:** mean-MAD-variance, Stern-Brocot, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Using the exact piecewise feasibility floor v_(feas)^(min)(L, d) established in the preceding paper, we re-index the canonical five-mean, six-MAD, 41-variance sweep directly onto the two-point window [v_(feas)^(min)(L, d), v_(2pt)^(R)], whose left end is the exact feasibility floor (the full feasible variance range is [v_(feas)^(min)(L, d), d/2]), yielding 1,230/1,230 feasible grid points (0 empty) with all 30/30 left-clipped pocket points dual-certified (Q(−L) ≥ 0). On the remaining uncertified branch—BELOW_EDGE_INTERIOR_2PT (305 points)—we prove the exact radical-squared third-moment law μ_3^2pt(d,v)=√(M_3(d,v)) with M₃(d, v) = 4v³(v − d²)/d² ∈ ℚ_(≥ 0), establish exact rational-square attainment along v = d²/(1 − s²) (s ∈ (0, 1) ∩ ℚ, hitting 19/305 exact grid points including (L,d,v)=((1)/(2),(1)/(4),(1)/(15)) with support -(1)/(5),+(1)/(3) and μ_3=(2)/(225)), and certify width-10⁻³ enclosing brackets on all 305/305 points via pure-integer isqrt and Stern–Brocot mediants. On 280 of the 286 irrational points (97.9%), Stern–Brocot strictly reduces the total denominator sum relative to the decimal grid (281 of all 305 points, counting the exact-square witness ((1)/(2),(1)/(4),(1)/(15)); e.g. [(1)/(105),(1)/(104)] vs. [(9)/(1000),(1)/(100)] at ((3)/(10),(7)/(25),(32683)/(400000))). All results are verified using strictly fractions.Fraction, math.isqrt, and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_re-indexed-feasible-1-230-point.pdf |  | `524ebd69a1c0890b771c71a731c3dc223aedcec40e971a0696afd0b24588066c` | [Zenodo](https://zenodo.org/records/25544855/files/Jung_2026_re-indexed-feasible-1-230-point.pdf?download=1) |
| re-indexed-feasible-1-230-point-reproduction-1.0.2.zip |  | `d5ba7ea0ae041a27f7f28dc3e86bba9259ea711f80535faf41cf44dccbbd8f36` | [Zenodo](https://zenodo.org/records/25544855/files/re-indexed-feasible-1-230-point-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_below_edge.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_below_edge.py` (-ISB, -ISBO): `SUMMARY PASSED=9 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25544855](https://doi.org/10.5281/zenodo.25544855) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509800](https://doi.org/10.5281/zenodo.25509800) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25422087](https://doi.org/10.5281/zenodo.25422087) |

## Cite

```bibtex
@misc{jung25422086,
  author = {Jung, Henry Chan},
  title = {Re-Indexed Feasible 1,230-Point Sweep and Exact Rational Enclosures for Interior Two-Point Mean-MAD-Variance Envelopes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25544855}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
