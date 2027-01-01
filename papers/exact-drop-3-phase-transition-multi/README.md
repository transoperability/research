# The Exact Drop-3 Phase Transition and Multi-Layer Type II Extremizers on Positive Syzygy Boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25466913](https://doi.org/10.5281/zenodo.25466913) · [All versions: 10.5281/zenodo.25466912](https://doi.org/10.5281/zenodo.25466912) · [Zenodo record](https://zenodo.org/records/25466913)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, numerical semigroups, Ap\'ery sets, Cohen--Macaulay type, embedding dimension, syzygy boxes, Cauchy--Lorentz Gram rank, phase transition.\\

## Abstract

For a numerical semigroup S = ⟨a₀, …, a_(e − 1)⟩ with Frobenius number g_(F)(S), Cohen–Macaulay type t(S), and any minimal generator m, the Apéry pairing drop Δ_(m)(S):= m − max_(δ ∈ S)|Ap(S, m) ∩ (δ + m − Ap(S, m))| governs the codimension of ceiling-window hole bursts and simultaneous Cauchy–Lorentz Gram extinction on positive syzygy boxes. Prior work established a rigid linear ceiling on embedding dimension at drop 1 (e ≤ t + 1) and a sharp two-regime duality at drop 2 (e ≤ 2t − 1 in Type II when m = 2r is even, C = δ + m ≡ 0 (mod m), and u ≡ r (mod 2r); and e ≤ t + 2 in Type I when C ≡ u (mod m)), yielding the universal ceiling e ≤ max (t + 2, 2t − 1), leaving open whether any linear bound in t survives at drop 3 and whether Type II extremizers at e = 2t − 1 admit unbounded Frobenius depth or non-multiplicity generators. We resolve both questions in full. First, we prove an exact Drop-3 phase transition (): for every fixed type t ≥ 1 and every m ≥ max (t + 4, 2t + 1) (even or odd), the singly punctured ordinary semigroup U_(m, t):= O_(m) {2m − t} has t(U_(m, t)) = t, unbounded embedding dimension e(U_(m, t)) = m − 1 → ∞, and exact drop Δ_(m)(U_(m, t)) = 3 at δ = 2m, realized by a 3-element defect D = {0, m + t, 3m − t} that breaks modular shift rigidity by swapping a minimal and a maximal non-zero Apéry element. Second, we construct an infinite two-parameter family of multi-layer Type II extremizers S_(r, ℓ) (r ≥ 3, ℓ ≥ 1,) attaining e = 2t − 1 and Δ_(2r)(S_(r, ℓ)) = 2 with unbounded Frobenius depth g_(F)(S_(r, ℓ)) = (2ℓ + 1)r → ∞, and we complete an exhaustive g_(F) ≤ 21 census across all 5,343 primitive numerical semigroups (), identifying exactly 9 Type II extremizer pairs (9 optimal-shift events), including the first multi-layer onset at g_(F) = 20 and the first non-multiplicity onset (m = 14 > a₀) at g_(F) = 21. Every theorem, positive-box ceiling burst, exact ℚ-rank Cauchy–Lorentz Gram extinction, and full census is certified by an independent zero-float Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-drop-3-phase-transition-multi-reproduction-1.0.0.zip |  | `f044fa7809b73a30bc6a8abeff5e8d4e669fd77ff84e2bfa0d8e4eb61bccb780` | [Zenodo](https://zenodo.org/records/25466913/files/exact-drop-3-phase-transition-multi-reproduction-1.0.0.zip?download=1) |
| Jung_2026_exact-drop-3-phase-transition-multi.pdf |  | `98fa1e7d1a9789b6b361849cfaa12fd27aba6c2153332743b3733a1b118c90ad` | [Zenodo](https://zenodo.org/records/25466913/files/Jung_2026_exact-drop-3-phase-transition-multi.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig_drop3collapse.py`, `verify_drop3collapse.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_drop3collapse.py` (-ISB, -ISBO): `ALL VERIFICATION SUITES PASSED (0 ERRORS, 0 FLOATS, 0 ASSERTS).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466913](https://doi.org/10.5281/zenodo.25466913) |

## Cite

```bibtex
@misc{jung25466912,
  author = {Jung, Henry Chan},
  title = {The Exact Drop-3 Phase Transition and Multi-Layer Type II Extremizers on Positive Syzygy Boxes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466913}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
