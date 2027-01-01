# Bézout Symmetry Breaking and the Exact Diagonally-Scaled Cut-Cone Characterization of All Sp × Sq-Symmetric Lorentzian Matrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25513012](https://doi.org/10.5281/zenodo.25513012) · [All versions: 10.5281/zenodo.25513011](https://doi.org/10.5281/zenodo.25513011) · [Zenodo record](https://zenodo.org/records/25513012)

**Keywords:** projection areas, Huh Problem 10, zonoid, Lorentzian matrix, cut cone, diagonally-scaled cut cone, Bezout identity, symmetry breaking, hypermetric, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Every zonoid Z ⊂ ℝ^(n) has a globally Lorentzian coordinate 2-projection area matrix P(Z) ∈ ℒor_(n)⁺, and every diagonally-scaled cut metric lies in the zonoid closure: DCUT_n ⊆ Z_n^full ⊆ Lor_n^+. A central structural question from asks whether these three cones coincide along the full two-block symmetric family M_(p, q)(a, b, c) (S_(p) × S_(q)-invariant hollow matrices with positive entries) for every 3 ≤ p < q, beyond the previously settled cases p = 2 and p = q. We answer this question affirmatively for all integers p, q ≥ 2 and all a, b, c > 0: align* M_p,q(a, b, c) ∈ Lor_p+q^+ & (ab)/(c^2) ≤ (pq)/((p - 1)(q - 1)) & M_p,q(a, b, c) ∈ DCUT_p+q M_p,q(a, b, c) ∈ Z_p+q^full. align*The proof uncovers a sharp arithmetic dichotomy at the Lorentzian ceiling ab/c² = pq/((p − 1)(q − 1)). By a two-line Universal Cut-Balance Lemma, every nonzero C ∈ CUT_(n) with nullvector u ∈ ker (C) satisfies∑_{i=1}^n u_i = 0and ∑_(i ∈ S)u_(i) = 0 on every active cut S. Consequently, an S_(p) × S_(q)-symmetric diagonal scaling realizes the ceiling if and only if gcd (p, q) > 1 (in which case a single unscaled uniform cut orbit suffices). Whenever gcd (p, q) = 1 (3 ≤ p < q), symmetric scaling is impossible, yet breaking symmetry at a single vertex via the unique Bézout triple dq − pu = ±1 (1 ≤ d ≤ ⌊(p − 1)/2⌋) yields an explicit two-orbit cut decomposition matching all five orbits identically. Remarkably, the same Bézout inequality μ ≤ 2λ guarantees a three-cut Interior Shift Lemma that sweeps the entire Lorentzian interior (0, pq/((p − 1)(q − 1))]. As a concrete consequence, M_(3, 4)(4/3, 3/2, 1) is a rational 7-point non-cut metric (ℳet₇ CUT₇, hypermetric excess 1) realized inDCUT_7 ⊆ {Z_7^{full}} by an explicit 8-cut formula. All algebraic identities and 431 coprime pairs (3 ≤ p < q ≤ 40) are certified in pure rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_b-zout-symmetry-breaking-exact-diagonally.pdf](Jung_2026_b-zout-symmetry-breaking-exact-diagonally.pdf) | 139,595 | `47bb462a9453364976afe0b7c9f676baca58e1bba5653039ee50690cf16ce9db` | [Zenodo](https://zenodo.org/records/25513012/files/Jung_2026_b-zout-symmetry-breaking-exact-diagonally.pdf?download=1) |
| b-zout-symmetry-breaking-exact-diagonally-reproduction-1.0.0.zip | 156,721 | `da6f95326729d46fa87e35def151f54f8c8d3a9450e3a5e3c7b0392ec26f4d4d` | [Zenodo](https://zenodo.org/records/25513012/files/b-zout-symmetry-breaking-exact-diagonally-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_spsq_dcut.py` (-ISB, -ISBO): `ALL CHECKS PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25513012](https://doi.org/10.5281/zenodo.25513012) |

## Cite

```bibtex
@misc{jung25513011,
  author = {Jung, Henry Chan},
  title = {Bézout Symmetry Breaking and the Exact Diagonally-Scaled Cut-Cone Characterization of All Sp × Sq-Symmetric Lorentzian Matrices},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25513012}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
