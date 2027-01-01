# Modular Dichotomy, Odd-Generator Rigidity (e ≤ t + 2), and the Exact Drop-2 Ceiling (e ≤ max(t + 2, 2t - 1)) for Numerical Semigroups on Positive Syzygy Boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25466900](https://doi.org/10.5281/zenodo.25466900) · [All versions: 10.5281/zenodo.25466899](https://doi.org/10.5281/zenodo.25466899) · [Zenodo record](https://zenodo.org/records/25466900)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, modular dichotomy, odd-generator rigidity, e ≤ t +

## Abstract

Let S(a) = ⟨a₀, …, a_(e − 1)⟩ ⊂ ℤ_(≥ 0) be a primitive numerical semigroup with Frobenius number g_(F)(a), type t(S(a)) = |PF (S(a))|, and minimal-generator Apéry set A = Ap (S(a), m) for m = a_(k). The exact ceiling-hole drop Δ_(m)(a) = m − max_(δ ∈ S(a))|A ∩ ((δ + m) − A)| governs the maximum number of Frobenius-shadow holes and simultaneous rank-0 Cauchy–Lorentz Gram extinctions on positive syzygy boxes. Prior work established the irreducible 3-plateau (Δ_(a_(k)) ≥ 3 for symmetric semigroups with e ≥ 4 and pseudo-symmetric semigroups with e ≥ 5) and showed that reducible semigroups can breach it via the even-generator family S_(r) = ⟨2r, …, 3r − 1, 3r + 1, …, 4r − 1⟩ (e = 2r − 1, t = r, Δ_(2r) = 2), leaving open the exact onset at t = 3 and the structural classification of Drop-2 semigroups. We resolve both questions completely by a single modular mechanism. Whenever Δ_(m)(a) = 2 is attained at C = δ + m, the surviving set B = A^(*) {u} omits a unique nonzero defect u ∈ A^(*) = A {0} and admits the exact poset anti-automorphism ϕ(w) = C − w on (B, ≤_(S)). Because A = {0} ⊔ {u} ⊔ B is a complete residue system modulo m, the two-element complement {0, u mod m} must be ϕ-invariant in ℤ/mℤ, forcing one of two mutually exclusive regimes: Type I (Swap Defect), C ≡ u (mod m), which forces e(S(a)) ≤ t(S(a)) + 2; or Type II (Half-Period Defect), m = 2r even, C ≡ 0 (mod m), and u ≡ r (mod m), which forces J ∩ (J + d) = ∅ and e(S(a)) ≤ 2t(S(a)) − 1. Consequently, every primitive numerical semigroup satisfies the universal Drop-2 ceiling Δ_(a_(k))(a) = 2 ⟹ e(S(a)) ≤ max (t(S(a)) + 2, 2t(S(a)) − 1) on all minimal generators, and the sharper Odd-Generator Rigidity bound e(S(a)) ≤ t(S(a)) + 2 on every odd minimal generator. In particular, every type-3 numerical semigroup with e ≥ 6 obeys Δ_(a_(k))(a) ≥ 3 on all minimal generators, proving that t = 4 (S₄, e = 7) is the exact universal onset of the 3-plateau collapse. Finally, the deleted-ordinary family T_(t) = O_(t + 3) {t + 6} (t ≥ 1) attains e = t + 2 and Δ_(m_(odd))(T_(t)) = 2 on an odd minimal generator for every t ≥ 1 with an explicit positive syzygy-box realization of m_(odd) − 2 rank-0 ceiling holes, proving exact sharpness of both bounds across every type t ≥ 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| modular-dichotomy-odd-generator-rigidity-e-reproduction-1.0.0.zip |  | `488a5811153d4052a1dc4f99aa72eac4fb91cc3aa7e5307bf4e599eab38655db` | [Zenodo](https://zenodo.org/records/25466900/files/modular-dichotomy-odd-generator-rigidity-e-reproduction-1.0.0.zip?download=1) |
| Jung_2026_modular-dichotomy-odd-generator-rigidity-e.pdf |  | `68cbcec7177b6fe447d8bc1ad18a7d24eb1bf06e59df3aa3b255eb29eb0724ca` | [Zenodo](https://zenodo.org/records/25466900/files/Jung_2026_modular-dichotomy-odd-generator-rigidity-e.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_drop2duality.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_drop2duality.py` (-ISB, -ISBO): `ALL VERIFICATION SUITES PASSED (0 ERRORS, 0 FLOATS, 0 ASSERTS).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466900](https://doi.org/10.5281/zenodo.25466900) |

## Cite

```bibtex
@misc{jung25466899,
  author = {Jung, Henry Chan},
  title = {Modular Dichotomy, Odd-Generator Rigidity (e ≤ t + 2), and the Exact Drop-2 Ceiling (e ≤ max(t + 2, 2t - 1)) for Numerical Semigroups on Positive Syzygy Boxes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466900}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
