# Dominant Zero Localization and Asymptotic Negativity of the Exponent Gap Coefficients

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25860827](https://doi.org/10.5281/zenodo.25860827) · [All versions: 10.5281/zenodo.25476523](https://doi.org/10.5281/zenodo.25476523) · [Zenodo record](https://zenodo.org/records/25860827)

**Keywords:** dominant singularity, argument principle, interval arithmetic, asymptotic negativity, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work showed that the mixed-regime boundary-locking exponent gap Δγ(m₀) = γ_(mono)(m₀) − γ_(over)(m₀) of the stretched-exponential peak variance family has formal asymptotic expansion C(u) = ∑_n=2^∞ c_n u^n = u^2(d)/(du) h(u) in u = m₀^(−1/2), where h(u) = -(2)/(u)(1-u) - (1)/(1-u) - (u)/(1+u), and observed that c_(n) < 0 for all 4 ≤ n ≤ 12. Here we resolve the localization of the real zero u_(*), its dominance in |z| ≤ 0.95, and the negativity of c_(n) for every n ≥ 4. First, using only ln (1 − u) ≤ −u − u²/2, we prove the elementary bound h^(′)(u) ≤ −u²/(1 − u)² − 1/(1 + u)² < 0 for all u ∈ (0, 1), guaranteeing that h has a unique simple real zero u_(*) ∈ (0, 1). Second, exact rational series bounds enclose u_(*) ∈ (0.6455, 0.6456), while 60-digit bisection yields u_(*) ≈ 0.64550046706338456939 (u_(*)⁻¹ ≈ 1.54918555605290606340, h^(′)(u_(*)) ≈ −4.564329). Third, an interval-arithmetic argument-principle certificate on |z| = 0.95 (N = 720 arcs, 30-digit mpmath.iv) encloses the winding number in [0.6118, 1.3882], certifying that it equals 1 and hence that u_(*) is the unique zero of h(z) in |z| ≤ 0.95. This gives a simple dominant pole of h^(′)(z)/h(z) with residue +1, asymptotic law c_(n) ∼ −u_(*)^(−(n − 1)), and Cauchy tail bound |c_(n) + u_(*)^(−(n − 1))| ≤ 69.46 ⋅ 0.95^(−(n − 2)) < u_(*)^(−(n − 1)) for all n ≥ 15. Combined with exact rational verification for 4 ≤ n ≤ 20 (with c₂₀/(−u_(*)⁻¹⁹) ≈ 0.99998259), this proves c_(n) < 0 for every n ≥ 4.

Open question. Theorems (in the paper) and (in the paper) close both real-axis localization (u_(*) ∈ (0.6455, 0.6456)) and sign determination across all orders (c_(n) < 0 for every n ≥ 4), with geometric growth factor u_(*)⁻¹ ≈ 1.549186 driven by the unique simple pole of h^(′)(z)/h(z) inside |z| ≤ 0.95. Two concise open questions remain: (1) extending the interval-arithmetic winding certificate from R = 0.95 to the full open unit disk |z| < 1 (which would make the residual parity law c_(n) + u_(*)^(−(n − 1)) …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| dominant-zero-localization-asymptotic-negativity-exponent-reproduction-1.0.1.zip | 395,689 | `ad4c3ddb00788a5b02740d20fbb52cb76828e90eb812272c0510a84a491e58f6` | [Zenodo](https://zenodo.org/records/25860827/files/dominant-zero-localization-asymptotic-negativity-exponent-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_dominant-zero-localization-asymptotic-negativity-exponent.pdf](Jung_2026_dominant-zero-localization-asymptotic-negativity-exponent.pdf) | 249,117 | `d0c5dd77b260e3b68684534fbf7ff5af3e1464f379ed04583edd39665d40c656` | [Zenodo](https://zenodo.org/records/25860827/files/Jung_2026_dominant-zero-localization-asymptotic-negativity-exponent.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `certify_winding_interval.py`, `paper.tex`, `raw`, `verify_dominant_zero.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `certify_winding_interval.py` (-IB, -IBO): `STATUS=PASS`
- `verify_dominant_zero.py` (-IB, -IBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25860827](https://doi.org/10.5281/zenodo.25860827) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25476524](https://doi.org/10.5281/zenodo.25476524) |

## Cite

```bibtex
@misc{jung25476523,
  author = {Jung, Henry Chan},
  title = {Dominant Zero Localization and Asymptotic Negativity of the Exponent Gap Coefficients},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25860827}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
