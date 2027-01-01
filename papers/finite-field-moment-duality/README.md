# Dual Coordinates for Moment Maps over Arbitrary Fields

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-27 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25687743](https://doi.org/10.5281/zenodo.25687743) · [All versions: 10.5281/zenodo.24898629](https://doi.org/10.5281/zenodo.24898629) · [Zenodo record](https://zenodo.org/records/25687743) · [한국어](README_KO.md)

**Keywords:** moment maps, generalized Reed-Solomon codes, barycentric interpolation, erasure recovery, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A vector of weights at n distinct nodes in an arbitrary field F is mapped to consecutive moments y_j = ∑_i=1^n a_i^j x_i. Building on the classical theory of barycentric Lagrange weights and generalized Reed–Solomon (GRS) duality, we present a unified exposition in moment coordinates: (1) a backward Horner recurrence computing the barycentric dual basis in O(n²) field operations; (2) the [n, n − m, m + 1]_(F) GRS kernel characterization for 0 ≤ m < n (with ker M_(n) = {0}) and its finite-field weight distribution; (3) two equivalent explicit formulas recovering x from m initial moments and any n − m known coordinates; and (4) the kernel and partial-recovery dichotomy for shifted contiguous windows y_(s), …, y_(s + m − 1) (s ≥ 1), together with a general zero-multiplier corollary (Z = {i: v_(i) = 0}) showing that unique recovery from m weighted moments and n − m coordinates S holds if and only if Z ⊆ S, with |F|^(|Z S|)-fold ambiguity otherwise. We also note that contiguity is sufficient rather than necessary: in characteristic p, {0, p, …, (m − 1)p} is MDS for every choice of distinct nodes. An exact pure-integer and extension-field replay checks the initial-segment identities over 𝔽₃, 𝔽₅, 𝔽₇ (n ≤ 3), 𝔽₄ (n ≤ 4), and 𝔽₉ (n ≤ 2), and the shifted-window identities over 𝔽₃, 𝔽₄, 𝔽₅ (n ≤ 3, s ∈ {1, 2}), including 13,742 shifted partial-recovery vectors (19,064 recovered coordinates), 78 ambiguity witnesses, 3,125 zero-multiplier corollary checks, 124 nonzero weight-distribution codewords, and 2 negative controls.

Open question. For a non-contiguous exponent set E of size m, which algebraic collision properties of the evaluation nodes {a_(i)} determine the minimum Hamming weight of ker M_(E), and which sets E guarantee the MDS property for all distinct node choices over a given 𝔽_(q)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| finite-field-moment-duality-reproduction-1.0.5.zip |  | `0f670000633f3a6134d7d4f60fc1ea6e27426feeb1d5a1a2e0656e6b9cd062ea` | [Zenodo](https://zenodo.org/records/25687743/files/finite-field-moment-duality-reproduction-1.0.5.zip?download=1) |
| Jung_2026_finite-field-moment-duality.pdf |  | `b3096c5e8249d1d4e4572f23dc6983f6df91a72779f6eb1fdfbafbedd35005d9` | [Zenodo](https://zenodo.org/records/25687743/files/Jung_2026_finite-field-moment-duality.pdf?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `MOMENT_DUAL_PASS systems=155 tuples=18292 kernels=489 partial_recoveries=93448 shifted_kernels=282 shifted_mds=282 shift`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25687743](https://doi.org/10.5281/zenodo.25687743) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25673933](https://doi.org/10.5281/zenodo.25673933) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25659068](https://doi.org/10.5281/zenodo.25659068) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984490](https://doi.org/10.5281/zenodo.24984490) |

## Cite

```bibtex
@misc{jung24898629,
  author = {Jung, Henry Chan},
  title = {Dual Coordinates for Moment Maps over Arbitrary Fields},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25687743}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
