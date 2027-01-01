# A New Infinite Special Case of the Planar Discrete Brunn-Minkowski Conjecture: Hexagonal Zonotopes with Generators u, v, u+v

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25615803](https://doi.org/10.5281/zenodo.25615803) · [All versions: 10.5281/zenodo.25452978](https://doi.org/10.5281/zenodo.25452978) · [Zenodo record](https://zenodo.org/records/25615803)

**Keywords:** discrete Brunn-Minkowski, hexagonal zonotope, Minkowski sum, lattice triangulation, planar convex geometry, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Conjecture 1 of Böröczky, Matolcsi, Ruzsa, Santos, and Serra (arXiv:1812.04117, Discrete Comput. Geom. 64, 2020) asks whether every pair of finite non-collinear sets A, B ⊂ ℝ² satisfies tr (A + B)^(1/2) ≥ tr (A)^(1/2) + tr (B)^(1/2), where tr (X) = 2|X|−b(X) − 2 is the size of any triangulation of X. Existing proofs settle the cases [A] = [B], B = A ∪ {b}, |B| = 3 (and sums of 3-point sets), and pairs without interior points. The diagonal subfamily H(m, m, m) appeared as an example in the Remark after Theorem 7 of, and the same Remark already implies the conjecture for H(p, q, r) with p, q, r ≥ 1 of the same parity, since H(m + 2a, m + 2b, m + 2c) = H(m, m, m) plus copies of the 3-point segments {0, u, 2u}, {0, v, 2v}, {0, w, 2w}; likewise H(p, q, 0) with p, q ∈ {2} ∪ [4, ∞) is a sum of 3-point segments. What is proved here is one argument for the whole family, including the parity-mixed cases (such as H(2, 1, 1) and H(3, 2, 1)) and H(1, 1, 0), together with the equality classification; here we prove Conjecture 1 for every hexagonal zonotope H(p, q, r) = {0, …, p}u + {0, …, q}v + {0, …, r}w with w = ±u ± v (p, q, r ∈ ℤ_(≥ 0), at least two positive) against every finite non-collinear A ⊂ ℝ²—allowing arbitrarily many interior points and [A] ≠ [B]—with equality for p, q, r ≥ 1 and w = u + v if and only if A is a translate of some H(a, b, c) with (a, b, c) proportional to (p, q, r). For arbitrary pairwise non-parallel u, v, w we prove the inequality with 2(pq + qr + rp) in place of tr (H(p, q, r)), and we show by example that the two numbers can differ. The decisive step is a two-layer 6-boundary bound: whenever each of k_(u), k_(v), k_(w) (the numbers of lines parallel to u, v, w meeting A, minus one) is smaller than the sum of the other two, and with d = k_(u) + k_(v) − k_(w), tr(A) ≤ 2|A|-b_6(A)-2 ≤ 2k_u k_v-⌈(d^2)/(2)⌉, obtained from the Nested L-Path Lemma for A and, for its 6-boundary interior A_(in), from the same lemma or a direct grid count; otherwise tr (A) ≤ 2k₍₁₎k₍₂₎, where k₍₁₎ ≤ k₍₂₎ ≤ k₍₃₎ are the three numbers in order. This combines with a 3-stage segment-peeling inequality and an exact 3-direction sum-of-squares duality identity. Finally, a mod-2 unimodular barrier over 𝔽₂² shows why no planar zonotope with four directions is unimodular; other third generators, 4-direction octagonal zonotopes and higher dimensions remain open. The integer identities and inequalities are formalized in Lean 4 (13 theorems, pure Init, zero sorry); the geometric steps are proved by hand. The proof is accompanied by exact Python checks without floating point (66,226 in the main script).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_new-infinite-special-case-planar-discrete.pdf](Jung_2026_new-infinite-special-case-planar-discrete.pdf) | 132,663 | `bca54c48de971064c386a364b0176e6df9f6851a66f78b0e121a476ca4964696` | [Zenodo](https://zenodo.org/records/25615803/files/Jung_2026_new-infinite-special-case-planar-discrete.pdf?download=1) |
| new-infinite-special-case-planar-discrete-reproduction-1.0.4.zip | 162,341 | `fc04af6eb057aedbda5ced396ee47dde6b2fa8bab85079beacea7cc7cd07588d` | [Zenodo](https://zenodo.org/records/25615803/files/new-infinite-special-case-planar-discrete-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `UnconditionalHexagonalZonotopeDiscreteBMAddendum.lean`, `check_generators.py`, `main.tex`, `verify_unconditional_hexagonal_zonotope_discrete_bm_addendum.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `UnconditionalHexagonalZonotopeDiscreteBMAddendum.lean`: ` Quot.sound]`
- `check_generators.py` (-ISB, -ISBO): `PASS`
- `verify_unconditional_hexagonal_zonotope_discrete_bm_addendum.py` (-ISB, -ISBO): `TOTAL_EXACT_CHECKS: 66226 / 66226 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25615803](https://doi.org/10.5281/zenodo.25615803) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25602474](https://doi.org/10.5281/zenodo.25602474) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25548837](https://doi.org/10.5281/zenodo.25548837) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25530542](https://doi.org/10.5281/zenodo.25530542) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25452979](https://doi.org/10.5281/zenodo.25452979) |

## Cite

```bibtex
@misc{jung25452978,
  author = {Jung, Henry Chan},
  title = {A New Infinite Special Case of the Planar Discrete Brunn-Minkowski Conjecture: Hexagonal Zonotopes with Generators u, v, u+v},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25615803}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
