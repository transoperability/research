# Exact Fiber Polytopes, Interior Unique Recovery, and Central q-Nomial Collisions for q-ary Cyclic Moving Sums

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25669675](https://doi.org/10.5281/zenodo.25669675) · [All versions: 10.5281/zenodo.25615179](https://doi.org/10.5281/zenodo.25615179) · [Zenodo record](https://zenodo.org/records/25669675)

**Keywords:** cyclic moving sum, fiber polytope, discrete tomography, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the complete combinatorial fiber structure of the cyclic moving-sum operator H_(N, W): {0, 1, …, q − 1}^(N) → ℤ_(≥ 0)^(N), defined by (H_N,W x)_i = ∑_j=0^W-1 x_(i+j) N, for every alphabet size q ≥ 2 and all integers 1 ≤ W ≤ N. Setting d = gcd (N, W) and m = N/d, every signal x decomposes across the d residue classes modulo d into a zero-grounded pattern with class slacks s_(r)(x) ∈ {0, …, q − 1} and total floor sum T(x) = ∑_r=0^d-1 L_r(x). We prove that the exact fiber size of x is the restricted-composition coefficient [t^T(x)] _r=0^d-1(1 + t + … + t^s_r(x)), determined by the slack vector and total floor sum of x; the complete fiber-size histogram depends only on (d, m, q) and is independent of W/d. Summing over all zero-grounded patterns yields three exact closed-form laws for all (q, N, W): (i) the exact number of distinct outputs is (q^(m) − (q − 1)^(m))^(d − 1)(q^(m) + (d − 1)(q − 1)^(m)); (ii) the exact number of uniquely recoverable inputs is 2(q^(m) − (q − 1)^(m))^(d) − B_(q)(m)^(d) + d(q − 2)^(m)B_(q)(m)^(d − 1), where B_(q)(m) = q^(m) − 2(q − 1)^(m) + (q − 2)^(m), revealing a genuinely non-binary class of interior uniquely recoverable signals for q ≥ 3 whose slack is isolated in a single residue class; and (iii) the maximum collision class size is the central q-nomial coefficient M_(q)(N, W) = [t^(⌊d(q − 1)/2⌋)](1 + t + … + t^(q − 1))^(d), yielding explicit polynomial and parity-split closed forms for d = 2, …, 6 (from M_(q) = q at d = 2 through M_q = (11)/(20)q^5 + (1)/(4)q^3 + (1)/(5)q at d = 6) and the exact d = 2 global Bayes error law E_(global, q)(2m, 2) = (1 − 1/q)^(N). For general integer cyclic convolution kernels h, we further prove that every non-injective kernel already collides on binary inputs (q_(min)(N, h) = 2). All closed-form laws, full fiber histograms, and binary-detection witnesses (482 cyclotomic pairs with N ≤ 120) are cross-checked by a standalone exact-rational Python verifier across 16 exhaustive (q, N, W) ensembles (q ∈ {2, 3, 4, 5}).

Open question. Two directions remain open in closed form: (a) determining the exact image cardinality and worst collision class for non-uniform positive integer cyclic kernels (H_h x)_i = ∑_j=0^W-1 h_j x_(i+j) N whose symbol polynomial P_h(z) = ∑_j=0^W-1 h_j z^j shares non-cyclotomic or higher-multiplicity roots with z^(N) − 1; and (b) computing the exact conditional Shannon entropy H(X ∣ H_(N, W)(X)) = q^(−N)∑_(F)|F|log |F|—which is expressible in finite terms via the slack distribution of Theorem (in the … Start here. Test the weighted triangular kernel h = (1, 2, 1) on N = 6 (P_(h)(z) = (1 + z)², which has a root at z = −1 of multiplicity 2): modify cyclic_window_sum in verify_qary_cyclic_sum.py to compute x_(i) + 2x_((i + 1) mod 6) + x_((i + 2) mod …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-fiber-polytopes-interior-unique-recovery.pdf |  | `0554706702dec6fde852bbc2a106569d42defefa04a44769e9b1fdd301490435` | [Zenodo](https://zenodo.org/records/25669675/files/Jung_2026_exact-fiber-polytopes-interior-unique-recovery.pdf?download=1) |
| exact-fiber-polytopes-interior-unique-recovery-reproduction-1.0.2.zip |  | `bc97b65dc4c757f3c271a8c7e3f7a083305e3212626b52fe5a15e78b34c61b88` | [Zenodo](https://zenodo.org/records/25669675/files/exact-fiber-polytopes-interior-unique-recovery-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `raw`, `verify_qary_cyclic_sum.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_qary_cyclic_sum.py` (-ISB, -ISBO): `SUITE5_BINARY_DETECTION: nk_cases=482/482 k1=OK`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25669675](https://doi.org/10.5281/zenodo.25669675) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25655365](https://doi.org/10.5281/zenodo.25655365) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615180](https://doi.org/10.5281/zenodo.25615180) |

## Cite

```bibtex
@misc{jung25615179,
  author = {Jung, Henry Chan},
  title = {Exact Fiber Polytopes, Interior Unique Recovery, and Central q-Nomial Collisions for q-ary Cyclic Moving Sums},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25669675}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
