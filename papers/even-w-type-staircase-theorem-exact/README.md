# The Even-w Type Staircase Theorem, Exact Two-Element Canonical-Gap Law, and the w=7 Odd-Width Standing Wave on <x-d, x-w, ..., x+w>

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25468327](https://doi.org/10.5281/zenodo.25468327) · [All versions: 10.5281/zenodo.25468326](https://doi.org/10.5281/zenodo.25468326) · [Zenodo record](https://zenodo.org/records/25468327)

**Keywords:** numerical semigroup, canonical trace, Cohen-Macaulay type, Apéry set, pseudo-Frobenius numbers, B2AGI, Transoperability, Theory of Transoperability, ToT, Cohen--Macaulay type, Ap\'ery set

## Abstract

We resolve three structural questions for the canonical trace ideal tr (S_(w, 2)) = K_(S_(w, 2))(S_(w, 2): K_(S_(w, 2))) of the two-parameter numerical semigroup family S_(w, 2)(p, d) = ⟨x − d, x − w, …, x + w⟩ with x = pd + 2, d = 2 − w + 2wm, and period T = d + w = 2wm + 2. First, for every even width w = 2s ≥ 2, the Cohen–Macaulay type t(k) along the half-period k = 0, …, T_(h) (T_(h) = wm + 1) forms an exact s-block staircase: block b = ⌊(k − 1)/(2m)⌋ repeats the pair (w + 2 + 2b, 2 + 2b) exactly m times. Consequently, although colen (k) and μ(k) are strictly palindromic across k ↔ T_(h) − k, the type satisfies the constant anti-palindromic sum t(k) + t(T_(h) − k) = 2w + 2 for every interior point 1 ≤ k ≤ wm, and the apex parity law t(m) ∈ {2, w + 2} drops out directly because k = m sits in block b = 0. Second, at every even-w, even-m apex (t = 2, PF (S_(w, 2)) = {q₀, F (S_(w, 2))}), the canonical gap obeys the exact linear law F (S_(w, 2)) − q₀ = (m/2 − 1)e + m(wm − w + 1), where e = x − d is the multiplicity. Third, we certify the next odd width w = 7 across m = 1, …, 6, confirming every invariant of the universal odd-w standing-wave law: μ = (16, 30, 21, 42), t = (8, 15), alternating left-half steps (7m + 8, 7m − 20), and midpoint colength 7m² − 5m + {13, −1}. All theorems are certified across 6/6 pure-integer gates with zero floating-point arithmetic, zero division or modulo operators, and byte-identical dual-mode output.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_even-w-type-staircase-theorem-exact.pdf](Jung_2026_even-w-type-staircase-theorem-exact.pdf) | 123,732 | `b7543a83f3e3cd3b9527d7f2265585b515743ac33f7ba7d17e71f5a88ebf33a4` | [Zenodo](https://zenodo.org/records/25468327/files/Jung_2026_even-w-type-staircase-theorem-exact.pdf?download=1) |
| even-w-type-staircase-theorem-exact-reproduction-1.0.0.zip | 131,443 | `93d0e0fd64d25a748b0021b526fdb2d47f31e457e22c6c708f8e99e1df089667` | [Zenodo](https://zenodo.org/records/25468327/files/even-w-type-staircase-theorem-exact-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq75.py` (-ISB, -ISBO): `SUMMARY: 6/6 gates PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468327](https://doi.org/10.5281/zenodo.25468327) |

## Cite

```bibtex
@misc{jung25468326,
  author = {Jung, Henry Chan},
  title = {The Even-w Type Staircase Theorem, Exact Two-Element Canonical-Gap Law, and the w=7 Odd-Width Standing Wave on <x-d, x-w, ..., x+w>},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25468327}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
