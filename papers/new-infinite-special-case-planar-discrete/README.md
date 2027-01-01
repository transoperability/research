# A New Infinite Special Case of the Planar Discrete Brunn-Minkowski Conjecture: Hexagonal Zonotopes with Generators u, v, u+v

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25668908](https://doi.org/10.5281/zenodo.25668908) · [All versions: 10.5281/zenodo.25452978](https://doi.org/10.5281/zenodo.25452978) · [Zenodo record](https://zenodo.org/records/25668908)

**Keywords:** discrete Brunn-Minkowski, hexagonal zonotope, Minkowski sum, lattice triangulation, planar convex geometry, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Conjecture 1 of Böröczky, Matolcsi, Ruzsa, Santos, and Serra (arXiv:1812.04117, Discrete Comput. Geom. 64, 2020) asks whether every pair of finite non-collinear sets A, B ⊂ ℝ² satisfies tr (A + B)^(1/2) ≥ tr (A)^(1/2) + tr (B)^(1/2), where tr (X) = 2|X|−b(X) − 2 is the size of any triangulation of X. Existing proofs settle the cases [A] = [B], B = A ∪ {b}, |B| = 3, and pairs without interior points. The Remark after Theorem 7 of states that Conjecture 1 holds when B is a sum of 3-point sets, and lists H(m, m, m) as an example. Applying Theorem 7 one summand at a time gives only tr (A + B₁ + … + B_(n))^(1/2) ≥ tr (A)^(1/2) + ∑_(i)tr (B_(i))^(1/2), which is weaker than the conjectured bound already for H(1, 1, 1), so we do not rely on that Remark. We give a direct proof for the whole family, together with the equality classification: Conjecture 1 for every hexagonal zonotope H(p, q, r) = {0, …, p}u + {0, …, q}v + {0, …, r}w with w = ±u ± v (p, q, r ∈ ℤ_(≥ 0), at least two positive) against every finite non-collinear A ⊂ ℝ²—allowing arbitrarily many interior points and [A] ≠ [B]—with equality for p, q, r ≥ 1 and w = u + v if and only if A is a translate of some H(a, b, c) with positive integers (a, b, c) proportional to (p, q, r), and for r = 0, p, q ≥ 1 if and only if A is a translate of some H(a, b, 0) with positive integers (a, b) proportional to (p, q). For arbitrary pairwise non-parallel u, v, w we prove the inequality with 2(pq + qr + rp) in place of tr (H(p, q, r)), and we show by example that the two numbers can differ. The decisive step is a two-layer 6-boundary bound: whenever each of k_(u), k_(v), k_(w) (the numbers of lines parallel to u, v, w meeting A, minus one) is smaller than the sum of the other two, and with d = k_(u) + k_(v) − k_(w), tr(A) ≤ 2|A|-b_6(A)-2 ≤ 2k_u k_v-⌈(d^2)/(2)⌉, obtained from the Nested L-Path Lemma for A and, for its 6-boundary interior A_(in), from the same lemma or a direct grid count; otherwise tr (A) ≤ 2k₍₁₎k₍₂₎, where k₍₁₎ ≤ k₍₂₎ ≤ k₍₃₎ are the three numbers in order. This combines with a 3-stage segment-peeling inequality and an exact 3-direction sum-of-squares duality identity. Finally, a mod-2 unimodular barrier over 𝔽₂² shows why no planar zonotope with four directions is unimodular. In December 2026, general proofs of Conjecture 1 and Conjecture 5 were claimed in unreviewed public preprints and repositories (not verified here); if those claims hold, the inequality above is a corollary and our contribution is the short self-contained proof for the hexagonal family, part (a) for arbitrary generators, and the equality classification, while higher dimensions remain open. The integer identities and inequalities are formalized in Lean 4 (13 theorems, pure Init, zero sorry); the geometric steps are proved by hand. The proof is accompanied by exact Python checks without floating point (66,226 in the main script).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_new-infinite-special-case-planar-discrete.pdf |  | `4c8ff6b72a07b0e8c9c9ddb9079c42215fb20baf303d728a559d891758bf804c` | [Zenodo](https://zenodo.org/records/25668908/files/Jung_2026_new-infinite-special-case-planar-discrete.pdf?download=1) |
| new-infinite-special-case-planar-discrete-reproduction-1.0.7.zip |  | `47af8383979b57ab410f1cc5d35bbc9f0b4bd1f6d60cb273f3756b5d68254f1a` | [Zenodo](https://zenodo.org/records/25668908/files/new-infinite-special-case-planar-discrete-reproduction-1.0.7.zip?download=1) |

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
| 1.0.7 | 2026-12-27 | [10.5281/zenodo.25668908](https://doi.org/10.5281/zenodo.25668908) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25655486](https://doi.org/10.5281/zenodo.25655486) |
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
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668908}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
