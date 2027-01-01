# The Odd-Locality Sum-Free Third-Moment Barrier and Analytic Exclusion of [12,6,≥ 3] from Binary Linear Fixed-Point Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25421619](https://doi.org/10.5281/zenodo.25421619) · [All versions: 10.5281/zenodo.25421618](https://doi.org/10.5281/zenodo.25421618) · [Zenodo record](https://zenodo.org/records/25421619)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, linear fixed-point codes, sum-free third-moment barrier, odd-locality dual weight, $[12, 6, \ge 3]$ exclusion

## Abstract

A binary linear [n, k, ≥ 3] code C ⊆ 𝔽₂^(n) with redundancy r = n − k belongs to the locality-w linear fixed-point class ℒ_(w) only if its dual code satisfies A_(w)(C^(⟂)) ≥ n. While the second-moment Parseval–Simplex barrier yields the universal quadratic redundancy law n(n − (4w − 2)) < 2^(r) − 1, it leaves the half-rate boundary [12, 6, ≥ 3] open for ℒ₃ with A₃(C^(⟂)) ≤ 12. Here we resolve this boundary analytically for all odd localities w ≥ 3. First, by Hamming-weight parity, the sum of any two weight-w dual codewords has even weight and hence never has weight w; therefore the dual-support set U_(w) = {u ∈ 𝔽₂^(r) {0}: wt (uH) = w} is strictly sum-free (T₃(U_(w)) = 0), collapsing the simplex third-moment identity to the exact closed form ∑_(x ≠ 0)a_(x)³ = t²(t + 3)2^(r − 3), where t = A_(w)(C^(⟂)). Combining this identity with an elementary ℓ₃ ≤ ℓ₂ cubic-variance upper bound over the column partition (S, S̄) produces a pure-integer polynomial third-moment barrier: whenever the scaled variance Ṽ = t(nm ⋅ 2^(r − 2) − D_(w)(n, r)t) ≥ 0 and the scaled third-moment excess G̃ > 0 satisfy nmṼ³ < G̃², the dual-weight count t is strictly excluded. At (r, n, w) = (6, 12, 3), this rules out t ∈ {10, 11, 12} and proves A₃(C^(⟂)) ≤ 9 < 12 for every [12, 6, ≥ 3] binary linear code, analytically excluding [12, 6, ≥ 3] from ℒ₃. Across all odd localities, the third-moment barrier uniformly tightens both tail exclusion thresholds and half-rate upper bounds: for w = 3, every [n, k, ≥ 3] code with k ≥ n/2 (n ≤ 13 or n = 15) and every [n, k, ≥ 3] code with k > n/2 (4 ≤ n ≤ 16) is analytically excluded from ℒ₃, leaving [14, 7, ≥ 3] (A₃ ≤ 15) as the first open half-rate case; for w ∈ {5, 7}, the entire r = 4 redundancy level collapses (n₀⁽³⁾ = w). All identities, integer certificates, and threshold tables are independently verified by a pure-integer, argument-free, read-only Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| odd-locality-sum-free-third-moment-reproduction-1.0.0.zip | 121,220 | `7e8cb64081686133aed52ff56c4f8748b353fa491969616a62f0dfd01700fe71` | [Zenodo](https://zenodo.org/records/25421619/files/odd-locality-sum-free-third-moment-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_odd-locality-sum-free-third-moment.pdf](Jung_2026_odd-locality-sum-free-third-moment.pdf) | 108,305 | `e50dcfc8e727665cbf8403bc34ea7f1b99486ae3b02e9320d0dbe964e4f1ef55` | [Zenodo](https://zenodo.org/records/25421619/files/Jung_2026_odd-locality-sum-free-third-moment.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_sum_free_third_moment.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25421619](https://doi.org/10.5281/zenodo.25421619) |

## Cite

```bibtex
@misc{jung25421618,
  author = {Jung, Henry Chan},
  title = {The Odd-Locality Sum-Free Third-Moment Barrier and Analytic Exclusion of [12,6,≥ 3] from Binary Linear Fixed-Point Codes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25421619}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
