# Colength Increments and Apex Pseudo-Frobenius Numbers for Even-Width Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-28 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25699086](https://doi.org/10.5281/zenodo.25699086) · [All versions: 10.5281/zenodo.25468378](https://doi.org/10.5281/zenodo.25468378) · [Zenodo record](https://zenodo.org/records/25699086)

**Keywords:** numerical semigroup, canonical trace, colength, Frobenius number, pseudo-Frobenius numbers, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We give exact closed forms for the colength increments and the apex pseudo-Frobenius sets at even width w = 2s ≥ 2 for the numerical semigroup family S_(w, 2)(p, d) = ⟨x − d, x − w, …, x + w⟩ (x = pd + 2, d = 2 − w + 2wm, T = 2wm + 2, T_(h) = wm + 1), certified by exact integer computation on a finite grid of (w, m) and conjectured for all even w. First, for the 17 pairs w = 2, 4 (2 ≤ m ≤ 6), w = 6 (2 ≤ m ≤ 5), w = 8 (2 ≤ m ≤ 4), the increment Δcolen (k) = colen (k + 1) − colen (k) obeys one piecewise-linear law across the entire left half 0 ≤ k < sm: segment q = 0 rises at constant slope wm − w + 1, while each subsequent segment q ≥ 1 flips sign as (−1)^(q), takes a cusp step of magnitude (w − 2q)(m − 1) + 1_(q = 1, m even), and then alternates strictly between signed values (−1)^(q)(wm − w + 2) (even k) and (−1)^(q)(wm − w) (odd k), causing every even segment boundary to collapse to the w-free value colen (2rm) = 2r(m − 1) + 1 (2r ≤ s). Second, at the nine odd-m apexes (w, m) ∈ {(2, 3), (2, 5), (2, 7), (4, 3), (4, 5), (6, 3), (6, 5), (8, 3), (10, 3)} (k = m, e = x − d, colen (m) = m(wm − w + 1)), all w + 2 elements of PF (S_(w, 2)) decompose into a single consecutive block of w + 1 elements (3d − (m − 1)/2)e + (colen (m) − wm − 2 + j) (0 ≤ j ≤ w) together with the Frobenius number F (S_(w, 2)) = 3de + 2colen (m) − 1. The same Frobenius formula holds at the even-m apexes m ∈ {2, 4}, w ∈ {2, 4, 6, 8}, so on the tested grid it does not depend on the parity of m. We conjecture that both laws hold for every even w ≥ 2 and every m ≥ 2 (the block structure for every odd m ≥ 3); a proof is open. All stated instances are certified (including full-period palindromy and the apex colen (m) formula) across 6/6 pure-integer gates with zero floating-point arithmetic, zero division or modulo operators, and byte-identical dual-mode output.

Open question. Closed-form proof of the universal apex Frobenius number. Prove Corollary 2 directly from the minimal generating set of S_(w, 2)(p(m), d) by exhibiting the Apéry maximum F (S_(w, 2)) + e = 3de + 2m(wm − w + 1) − 1 + e and bounding every other residue minimum for every even w ≥ 2 and every m ≥ 2.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| even-w-colength-increment-law-complete-reproduction-1.0.5.zip |  | `ef3806fdb4b27d8c249a83957845e65c8a014dac86a581f6f83514eddb771ab0` | [Zenodo](https://zenodo.org/records/25699086/files/even-w-colength-increment-law-complete-reproduction-1.0.5.zip?download=1) |
| Jung_2026_even-w-colength-increment-law-complete.pdf |  | `77f9af8fa8f5ad073b37359ed3926e31e6425b5d7330b099181de8c472307a00` | [Zenodo](https://zenodo.org/records/25699086/files/Jung_2026_even-w-colength-increment-law-complete.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq77.py` (-ISB, -ISBO): `SUMMARY: 6/6 gates PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25699086](https://doi.org/10.5281/zenodo.25699086) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25692874](https://doi.org/10.5281/zenodo.25692874) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25685760](https://doi.org/10.5281/zenodo.25685760) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678617](https://doi.org/10.5281/zenodo.25678617) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25486799](https://doi.org/10.5281/zenodo.25486799) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468379](https://doi.org/10.5281/zenodo.25468379) |

## Cite

```bibtex
@misc{jung25468378,
  author = {Jung, Henry Chan},
  title = {Colength Increments and Apex Pseudo-Frobenius Numbers for Even-Width Semigroups},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25699086}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
