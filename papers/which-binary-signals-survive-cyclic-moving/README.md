# Which Binary Signals Survive a Cyclic Moving Average? A gcd Criterion and Its Worst Collisions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25524544](https://doi.org/10.5281/zenodo.25524544) · [All versions: 10.5281/zenodo.25524543](https://doi.org/10.5281/zenodo.25524543) · [Zenodo record](https://zenodo.org/records/25524544)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, its worst collisions, which binary signals survive a cyclic moving average a gcd criterion and its worst collisions, discrete tomography, moving average, binary signals, inverse problems

## Abstract

Let H_(N, W): {0, 1}^(N) → ℤ_(≥ 0)^(N) be the cyclic moving-sum operator of window width W on binary signals of length N, defined by (H_N,W x)_i = ∑_j=0^W-1 x_(i+j) N. Setting d = gcd (N, W) and m = N/d, we prove a complete combinatorial and spectral characterization of H_(N, W) for all integers 1 ≤ W ≤ N. First, H_(N, W) is injective on {0, 1}^(N) if and only if d = 1; when d = 1, we give an explicit O(N) telescoping rational inversion formula requiring neither discrete Fourier transforms nor matrix factorization. Second, for arbitrary d ≥ 1, partitioning ℤ/Nℤ into its d residue classes modulo d yields the exact fiber size |H_(N, W)⁻¹(H_(N, W)(x))| = C(a(x) + b(x), a(x)), where a(x) and b(x) count the all-0 and all-1 residue classes of x. Consequently, the entire fiber-size histogram depends only on (d, m) and is independent of W/d, the exact number of distinct outputs is (2^(m) − 1)^(d − 1)(2^(m) + d − 1), the number of uniquely recoverable inputs is 2(2^(m) − 1)^(d) − (2^(m) − 2)^(d), and the worst collision class has exact size C(d, ⌊d/2⌋), forcing a worst-case Bayes decoding error floor of 1 − 1/C(d, ⌊d/2⌋). Third, we establish a sharp regime dichotomy: at half-window W = N/2 (m = 2), global Bayes error approaches 1 exponentially, whereas at fixed W = 2 with even N (d = 2), the worst-case error remains permanently 1/2 while the global Bayes error is exactly 2^(−N). All finite-case formulas are independently cross-checked by a standalone exact-rational Python verifier across all 55 pairs with 2 ≤ W < N ≤ 12 and 7,224 coprime inversions. We also delineate why a cyclic moving sum is a minimal algebraic model of periodic temporal binning rather than a biophysical haemodynamic response model.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| which-binary-signals-survive-cyclic-moving-reproduction-1.0.0.zip |  | `87e0cd52eb21f8584ce9500a18a368551698e127b0b2077d6674eb227b1f941e` | [Zenodo](https://zenodo.org/records/25524544/files/which-binary-signals-survive-cyclic-moving-reproduction-1.0.0.zip?download=1) |
| Jung_2026_which-binary-signals-survive-cyclic-moving.pdf |  | `3da87885b074e21cff5529403e8a1a779c3ae3b893d174308218387832f2fb30` | [Zenodo](https://zenodo.org/records/25524544/files/Jung_2026_which-binary-signals-survive-cyclic-moving.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `raw`, `verify_cyclic_moving_sum.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_cyclic_moving_sum.py` (-ISB, -ISBO): `SUITE4_REGIMES: d2_Eglob=['1/16', '1/64', '1/256', '1/1024', '1/4096'] half_Eglob=['1/16', '5/32', '67/256', '47/128', '`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25524544](https://doi.org/10.5281/zenodo.25524544) |

## Cite

```bibtex
@misc{jung25524543,
  author = {Jung, Henry Chan},
  title = {Which Binary Signals Survive a Cyclic Moving Average? A gcd Criterion and Its Worst Collisions},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25524544}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
