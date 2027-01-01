# Apéry Poset Duality, Exact Drop-1 Rigidity (e = t + 1), and the Collapse of the Irreducible 3-Plateau for General Numerical Semigroups on Positive Syzygy Boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-23 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25546716](https://doi.org/10.5281/zenodo.25546716) · [All versions: 10.5281/zenodo.25457757](https://doi.org/10.5281/zenodo.25457757) · [Zenodo record](https://zenodo.org/records/25546716)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, apéry poset duality, exact drop-1 rigidity, e = t +, numerical semigroups

## Abstract

For a primitive numerical semigroup S(a) = ⟨a₀, …, a_(e − 1)⟩ of embedding dimension e and type t = |PF (S(a))|, the minimum one-step hole-burst drop along a minimal generator a_(k) is Δ_(a_(k))(a):= a_(k) − max_(δ ∈ S(a))μ_(a_(k))(δ + a_(k)), where μ_(m)(δ + m) = |A ∩ (M − A + t_(δ))| counts the shifted reflection intersection of the Apéry set A = Ap (S(a), m) (M = g_(F)(a) + m, t_(δ) = δ − g_(F)(a)). Earlier work established the unified irreducible classification Δ_(min)^(irr)(e, t) = min (3, e − t) for all symmetric (t = 1) and pseudo-symmetric (t = 2) numerical semigroups, where Δ_(a_(k))(a) rises to a sharp plateau of 3 whenever e − t ≥ 3. Here we turn to the general (reducible) regime and prove two contrasting results. First, we prove the Universal Drop-1 Poset-Duality Classification (): Δ_(m)(a) ≥ 1 holds for every primitive numerical semigroup, and for a minimal generator m = a_(k), equality Δ_(a_(k))(a) = 1 holds if and only if the nonzero Apéry set A^(*) = A {0} is palindromic (A^(*) = (M + w₁) − A^(*), w₁ = min (A^(*))), attained uniquely at the positive shift t_(δ) = +w₁. In that case, ϕ(w) = M + w₁ − w is an exact poset anti-automorphism of (A^(*), ≤_(S)) mapping the e − 1 minimal elements {a₀, …, a_(e − 1)} {a_(k)} bijectively onto the t maximal elements PF (S(a)) + a_(k), forcing PF (S(a)) = {g_(F)(a) + w₁ − a_(j): j ≠ k} and the exact rigidity e(S(a)) = t(S(a)) + 1. Every numerical semigroup with e ≠ t + 1 therefore obeys Δ_(a_(k))(a) ≥ 2 (Corollary). Second, we prove the Collapse of the Irreducible 3-Plateau (): for every r ≥ 3, the reducible family S_(r) = ⟨2r, …, 3r − 1, 3r + 1, …, 4r − 1⟩ has e = 2r − 1, t = r, and arbitrarily large excess e − t = r − 1, yet attains Δ_(2r)(S_(r)) = 2. In particular, S₄ (e = 7, t = 4, e − t = 3, Δ₈ = 2) refutes Δ_(a_(k))(a) ≥ min (3, e − t) for reducible semigroups. Finally, we exhibit explicit positive syzygy-box realizations on the ordinary Drop-1 family O_(e) and the Drop-2 collapse family S_(r), certifying simultaneous rank-0 Cauchy–Lorentz extinction on all ceiling holes against exact full ℚ-rank on surviving palindromic weights (). All theorems and finite witnesses are verified by a standalone exact rational Python script using only fractions.Fraction and integer arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_apery-poset-duality-exact-drop-1.pdf |  | `a9180ffcf6aed793bbb09f903ab9fa34dbfba377c8b814a55b3b9c8bc1334d4c` | [Zenodo](https://zenodo.org/records/25546716/files/Jung_2026_apery-poset-duality-exact-drop-1.pdf?download=1) |
| apery-poset-duality-exact-drop-1-reproduction-1.0.2.zip |  | `1dbf70be5eac80d67c36fc6b1e8d22cbc6095f6131db85c18a7d110e336d15f3` | [Zenodo](https://zenodo.org/records/25546716/files/apery-poset-duality-exact-drop-1-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_gendroprigid.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_gendroprigid.py` (-ISB, -ISBO): `ALL 4 SUITES PASSED WITH 0 FAILURES (EXACT RATIONAL / ZERO-FLOAT).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25546716](https://doi.org/10.5281/zenodo.25546716) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25511138](https://doi.org/10.5281/zenodo.25511138) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25457758](https://doi.org/10.5281/zenodo.25457758) |

## Cite

```bibtex
@misc{jung25457757,
  author = {Jung, Henry Chan},
  title = {Apéry Poset Duality, Exact Drop-1 Rigidity (e = t + 1), and the Collapse of the Irreducible 3-Plateau for General Numerical Semigroups on Positive Syzygy Boxes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25546716}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
