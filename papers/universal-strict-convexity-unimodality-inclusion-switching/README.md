# Universal Strict Convexity and Unimodality of Inclusion-Switching Defect Ratios on Z>=2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25865644](https://doi.org/10.5281/zenodo.25865644) · [All versions: 10.5281/zenodo.25459546](https://doi.org/10.5281/zenodo.25459546) · [Zenodo record](https://zenodo.org/records/25865644)

**Keywords:** defect ratio unimodality, strict convexity, log-concavity, log-convexity, inclusion switching, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers d ≥ 2 and a ≥ 2, let W(d, a) = C(a + d − 1, a) − d denote the uniform blow-up defect weight, and define the consecutive ratio g_(k)(a) = W(k + 1, a)/W(k, a) and inclusion ratio f_d,c(a)=W(d,a)/W(c,a)=_k=d^c-1g_k(a)^-1 for 2 ≤ d < c. Prior work on isolated degree-2 inclusion switching 𝒟₁^((h, c)) = (h, c, c + 1) ↔ 𝒟₂^((h, c)) = (2, h, c, c + 1) established global uniqueness and the exact h^(3/2) Puiseux law for the quartic switching boundary r_(h)^((i))(c) = 0 at budget â = 3, leaving open whether r_(h)^((i))(c) > 0 guarantees tail positivity of R_(i)^((h, c))(a + 1) − R_(i)^((h, c))(a) for every integer a ≥ 3. Here we prove a strictly stronger universal strict convexity and unimodality theorem in elementary, unconditional form, and extend it to the full domain ℤ_(≥ 2). First, writing g_(c)(a) = 1 + a/c + h_(c)(a) with h_(c)(a) = (a − 1)/W(c, a), we prove that for every c ≥ 3 and a ≥ 3, h_(c) is strictly decreasing and strictly log-convex, so 0 < Δ²h_(c)(a) = Δ²g_(c)(a) < h_(c)(a) (with c = 2 sharp since g₂ is affine). Second, we prove that g_(k) is strictly log-concave on ℤ_(≥ 3) for every k ≥ 2, and prove via exact factorization that a = 2 is sharp for all k ≥ 8. Third, combining these with exact rational second-difference identities at a = 2, we prove that every normalized defect ratio R(a)=1+g_c(a)+∑_d=2^c-1α_d f_d,c(a) with α_(d) ≥ 0 and c ≥ 3 is strictly convex and strictly unimodal on ℤ_(≥ 2), attaining its minimum. In particular, for i = 1 (2 ≤ h < c) and i = 2 (3 ≤ h < c), r_(h)^((i))(c) ≥ 0 implies strict ascent for all a ≥ 4, and r_(h)^((i))(c) > 0 implies strict ascent for all a ≥ 3.

Open question. Uniform coefficient positivity of shifted numerators. Corollary (in the paper) proves unconditionally that R_(i)^((h, c))(a + 1) − R_(i)^((h, c))(a) > 0 for every integer a ≥ 3 whenever r_(h)^((i))(c) > 0. Let P_(i)^((h, c))(u):= (R_(i)^((h, c))(a + 1) − R_(i)^((h, c))(a)) W(c, a) W(c, a + 1) with a = u + 3, a polynomial in u. It remains open whether all coefficients of P_(i)^((h, c))(u) are non-negative at c = c₊^((i))(h) + 1 for every h ≥ 11.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-strict-convexity-unimodality-inclusion-switching-reproduction-1.0.3.zip | 134,139 | `9e4bfa41cf923c04a6ad56a1a1cf751d9e8b3d83fe9e90ee0c94840470d05a4c` | [Zenodo](https://zenodo.org/records/25865644/files/universal-strict-convexity-unimodality-inclusion-switching-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_universal-strict-convexity-unimodality-inclusion-switching.pdf](Jung_2026_universal-strict-convexity-unimodality-inclusion-switching.pdf) | 120,239 | `cdaaaeae88c5f4fd955c7afcddff383c7e0cda7df2a6f947e263c52ea1b62e0a` | [Zenodo](https://zenodo.org/records/25865644/files/Jung_2026_universal-strict-convexity-unimodality-inclusion-switching.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_h127.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h127.py` (-ISB, -ISBO): `=== SUMMARY: 22/22 checks PASSED ===`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25865644](https://doi.org/10.5281/zenodo.25865644) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25459547](https://doi.org/10.5281/zenodo.25459547) |

## Cite

```bibtex
@misc{jung25459546,
  author = {Jung, Henry Chan},
  title = {Universal Strict Convexity and Unimodality of Inclusion-Switching Defect Ratios on Z>=2},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25865644}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
