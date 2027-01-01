# Sharp Variance-Constrained Even Central Moment Lower Bounds and Simultaneous Three-Point Attainment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25516030](https://doi.org/10.5281/zenodo.25516030) · [All versions: 10.5281/zenodo.25516029](https://doi.org/10.5281/zenodo.25516029) · [Zenodo record](https://zenodo.org/records/25516030)

**Keywords:** moment problem, even central moments, mean absolute deviation, variance trapezoid, three-point extremal law, B2AGI, Transoperability, Theory of Transoperability, ToT, variance

## Abstract

Earlier work established exact closed-form upper and lower bounds for all even central moments μ_(2k)(Y) = 𝔼[Y^(2k)] (k ≥ 1) of a centered random variable Y = X − μ on [−L, R] (L, R > 0, L + R = 1) with prescribed mean absolute deviation d = 𝔼|Y|, leaving open how the feasible variance v = 𝔼[Y²] ∈ [v_(min)(L, d), d/2] sharpens the lower bound for k ≥ 2. We resolve the lower-bound half completely in closed form for every integer k ≥ 1 and every (d, v) in the feasible variance trapezoid 𝒯_(L). Setting S = min (L, R) and T = max (L, R) = 1 − S, we prove that M_(2k)^(min)(L, d, v) = v^(2k − 1)/d^(2k − 2) when v ≤ Sd (possible only for d ≤ S), and M_2k^min(L,d,v)=(d)/(2)(S^2k-1+s^2k-1) with s=(2v)/(d)-S∈(S,T] when v > Sd. The proof uses a single elementary dual certificate combining Young’s inequality and the mean value theorem. Both regimes are attained simultaneously for all k ≥ 1 by explicit three-point laws—the symmetric law τ_(d, v) on {−v/d, 0, v/d} and the asymmetric law α_(S, d, v) placing mass at the nearer endpoint S and −s (or sign reflection)—joining C¹-smoothly across the seam v = Sd. Minimizing over v recovers the earlier variance-free lower bound, while at v = d/2 the bound reaches the exact upper envelope M_(2k)^(max)(L, d). All results are certified by a pure exact-rational verifier using only fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sharp-variance-constrained-even-central-moment.pdf |  | `cd7c20b414e03ff0e4ddf3598feceb73f78f1e2f22c597efe46d58332489e114` | [Zenodo](https://zenodo.org/records/25516030/files/Jung_2026_sharp-variance-constrained-even-central-moment.pdf?download=1) |
| sharp-variance-constrained-even-central-moment-reproduction-1.0.0.zip |  | `450f9706f5c0137e014761aefd9cea7fdc34438f9c6b3573dd7136723ff0388f` | [Zenodo](https://zenodo.org/records/25516030/files/sharp-variance-constrained-even-central-moment-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_var_even_min.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_var_even_min.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25516030](https://doi.org/10.5281/zenodo.25516030) |

## Cite

```bibtex
@misc{jung25516029,
  author = {Jung, Henry Chan},
  title = {Sharp Variance-Constrained Even Central Moment Lower Bounds and Simultaneous Three-Point Attainment},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25516030}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
