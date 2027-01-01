# The Second Post-Critical Regime (s ≥ w+1): Exact Tripartition into m=2 Descent, m=3 Tent, and m≥ 4 Law normalfont (Verified grid: w ∈ {3,5,7,9}, m ∈ {2,3,4,5})

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25829521](https://doi.org/10.5281/zenodo.25829521) · [All versions: 10.5281/zenodo.25468775](https://doi.org/10.5281/zenodo.25468775) · [Zenodo record](https://zenodo.org/records/25829521)

**Keywords:** numerical semigroup, canonical trace ideal, Cohen-Macaulay type, palindromic tent, post-critical regime, B2AGI, Transoperability, Theory of Transoperability, ToT, Cohen--Macaulay type

## Abstract

Beyond the breakdown wall at s = w + 1 along the strictly linear (non-modular) right echo ladder p_(j) = p₀ + j, j_(R)(k) = 2(k + 1)m of the odd-w almost-interval family S_(j) = ⟨x_(j) − d, x_(j) − w, …, x_(j) + w⟩ (d = 2 − w + 2wm, T = d + w = 2 + 2wm), we parameterize the second post-critical regime by k = k^(*) + w + 1 + u (k^(*) = (w − 1)/2, 0 ≤ u ≤ w − 1). For w ∈ {3, 5, 7, 9} and m ∈ {2, 3, 4, 5} (exact computation), the right echo keeps the universal Frobenius remainder R(w, m) = m(d − w) − 1, advances with constant Frobenius quotient slope Δq_(R) = 2m − 1 (verified across all w ∈ {3, 5, 7, 9} and m ∈ {2, 3, 4, 5}), and carries the exact Cohen–Macaulay type t_(R)(u) = 2(u + 1); the laws are conjectured for all odd w ≥ 3 and m ≥ 2 and no proof is given. Within the verified grid, the canonical trace ideal tr(K(S_(j))) = K(S_(j)) + (S_(j): K(S_(j))) splits into three sharply distinct closed-form laws: for m = 2, (μ, colen) = (2w + 1, 2w + 2) at u = 0 followed by a constant-μ linear descent (2w + 2, 2(w − u) + 1) over 1 ≤ u ≤ w − 1; for m = 3, an exact palindromic tent μ = 3w + 2|u − k^(*)|, colen = 6w + 5 − 4|u − k^(*)| over 0 ≤ u ≤ w − 1; and for m ∈ {4, 5} (conjectured for all m ≥ 4), a clean linear law μ = 4w − 1 − 2u with colen = 2(w + 1 + u)(m − 1) + 3 for 0 ≤ u ≤ w − 2 and an exact +1 excess over the interior law to colen = 4w(m − 1) + 4 at u = w − 1. All verified-grid claims are certified by a standalone pure-integer verifier across 112 checks (96 distinct parameter points plus 16 sequence checks).

Open question. Third regime (u ≥ w). Beyond the boundary excess at u = w − 1 for m ≥ 4, does the right echo ladder enter a third regular regime with a further slope change in μ_(R) and colen_(R), and where does the m-threshold shift?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| second-post-critical-regime-exact-tripartition-reproduction-1.0.3.zip |  | `9310de92d3fa5bdb65e40980c17db7ae8fd0963c020d0caebc8abe807cf057b4` | [Zenodo](https://zenodo.org/records/25829521/files/second-post-critical-regime-exact-tripartition-reproduction-1.0.3.zip?download=1) |
| Jung_2026_second-post-critical-regime-exact-tripartition.pdf |  | `137b266fd5cde9d505bfc5442b13b85436a2800bcbfaf2636abb52d08605dec5` | [Zenodo](https://zenodo.org/records/25829521/files/Jung_2026_second-post-critical-regime-exact-tripartition.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq84.py` (-ISB, -ISBO): `RESULT: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25829521](https://doi.org/10.5281/zenodo.25829521) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678649](https://doi.org/10.5281/zenodo.25678649) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25511324](https://doi.org/10.5281/zenodo.25511324) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468776](https://doi.org/10.5281/zenodo.25468776) |

## Cite

```bibtex
@misc{jung25468775,
  author = {Jung, Henry Chan},
  title = {The Second Post-Critical Regime (s ≥ w+1): Exact Tripartition into m=2 Descent, m=3 Tent, and m≥ 4 Law normalfont (Verified grid: w ∈ {3,5,7,9}, m ∈ {2,3,4,5})},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25829521}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
