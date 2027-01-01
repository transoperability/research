# Third-Order Curvature Dichotomy, Leading-Order Cancellation, and Sign Alternation of Blow-Up Defect Ratios

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25460824](https://doi.org/10.5281/zenodo.25460824) · [All versions: 10.5281/zenodo.25460823](https://doi.org/10.5281/zenodo.25460823) · [Zenodo record](https://zenodo.org/records/25460824)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, defect ratio, third forward difference, complete monotonicity, asymptotic cancellation, exact rational arithmetic

## Abstract

For integers d ≥ 2 and a ≥ 2, let W(d, a) = C(a + d − 1, a) − d be the uniform blow-up defect weight, with consecutive ratio g_(c)(a) = W(c + 1, a)/W(c, a), excess term h_(c)(a) = (a − 1)/W(c, a), and inclusion ratio f_(d, c)(a) = W(d, a)/W(c, a) (2 ≤ d < c). Earlier work established global strict convexity Δ²f_(d, c)(a) > 0 and Δ²g_(c)(a) > 0 on all of ℤ_(≥ 2) for c ≥ 3, leaving open the third-order curvature Δ³. Using the exact quintic-stage factorization W(d,5)=(1)/(120)d(d-1)q_5(d) with q₅(x) = x³ + 11x² + 46x + 96, we prove four sharp results at a = 2 and beyond. First, -Δ^3 g_c(2)=-Δ^3 h_c(2)=(2(c-2)(c+1)(c^3+5c^2+4c+36))/((c-1)q_3(c)q_4(c)q_5(c))>0 for every c ≥ 3, sharing the exact factor (c − 2)(c + 1) with Δ²g_(c)(2) and vanishing solely at c = 2. Second, Δ³f_(d, c)(2) exhibits a sharp dichotomy: for every fixed small degree d ∈ {2, 3, 4}, Δ³f_(d, c)(2) < 0 holds for all c > d, whereas for the adjacent pair d = c − 1, Δ³f_(c − 1, c)(2) is strictly negative for c ∈ {3, 4, 5} and strictly positive for every integer c ≥ 6, with minimal counterexample Δ^3 f_5,6(2)=(1)/(4920)>0. More generally, for every fixed gap k = c − d ≥ 1, lim_(c → ∞)c²Δ³f_(c − k, c)(2) = 2k > 0, and even at a = 3 universal negativity fails at (d, c) = (10, 11) with Δ^3 f_10,11(3)=(7)/(679745)>0. Third, despite Δ³f_(c − 1, c)(2) ∼ +2/c², adding g_(c) cancels the c⁻² term identically: Δ³(g_(c) + f_(c − 1, c))(2) < 0 for every c ≥ 3, decaying as −10/c³. Fourth, exact rational verification confirms (−1)^(m)Δ^(m)h_(c)(a) > 0 across 0 ≤ m ≤ 9, 3 ≤ c ≤ 12, 2 ≤ a ≤ 7 (600 checks) and through m = 20 for h₃(2), supporting complete monotonicity of h_(c) on ℤ_(≥ 2). DOI: doi:10.5281/zenodo.00000000

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| third-order-curvature-dichotomy-leading-order-reproduction-1.0.0.zip |  | `6cae818636bb2db724211d6d829694c37e52554eadb27661156d3864daa257ad` | [Zenodo](https://zenodo.org/records/25460824/files/third-order-curvature-dichotomy-leading-order-reproduction-1.0.0.zip?download=1) |
| Jung_2026_third-order-curvature-dichotomy-leading-order.pdf |  | `1012edc3aedd5efda60bb720c86aef93b886c5ecc0fe89046c0f9a3f9fa95525` | [Zenodo](https://zenodo.org/records/25460824/files/Jung_2026_third-order-curvature-dichotomy-leading-order.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h129.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h129.py` (-ISB, -ISBO): `SUMMARY: 12/12 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25460824](https://doi.org/10.5281/zenodo.25460824) |

## Cite

```bibtex
@misc{jung25460823,
  author = {Jung, Henry Chan},
  title = {Third-Order Curvature Dichotomy, Leading-Order Cancellation, and Sign Alternation of Blow-Up Defect Ratios},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25460824}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
