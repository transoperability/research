# Cross-Closure Digraph Acyclicity and the Exact One-Eighth Constant for Tri-Level Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-28 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25709287](https://doi.org/10.5281/zenodo.25709287) · [All versions: 10.5281/zenodo.25526547](https://doi.org/10.5281/zenodo.25526547) · [Zenodo record](https://zenodo.org/records/25709287)

**Keywords:** numerical semigroups, Apery set, symmetry drop, pseudo-Frobenius numbers, type minus embedding dimension, Sidon sets, directed acyclic graph, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

For a numerical semigroup S ≠ ℕ with multiplicity m₀ = min (S {0}), embedding dimension e(S), and type t(S), the symmetry drop d_(m₀)(S) = m₀ − max_(C ∈ ℤ)N_(m₀)(C) introduced in our companion series counts the Apéry elements failing symmetric pairing at an optimal center C₀^(*). Whereas arbitrary numerical semigroups satisfy the universal ceiling t(S) - e(S) ≤ d_m_0(S)2 + O(d_m_0(S)) with leading constant 1/2, tri-level (all-k invariant) semigroups—those whose Apéry pair sums lie in {C₀^(*) − m₀, C₀^(*), C₀^(*) + m₀}, equivalently d_(2m₀)(S) = d_(m₀)(S)—admit an elementary involution-halving ceiling of 1/4, while height-3 shifted sum-free Sidon families achieve 1/8. Within this symmetry-drop framework, whether higher-height tri-level constructions could activate cross-pairs between small defect elements and their complements to surpass 1/8 remained open. We resolve this question completely by proving that the exact asymptotic constant is 1/8. The mechanism is an exact integer cross-closure identity () valid for every lower-tri-level semigroup (U_(≥ 2)⁻(C₀^(*)) = ∅): whenever two active reducible sums y₁ = u₁ + v and y₂ = u₂ + v̄ share a complementary defect pair (v, v̄), their cross-differences y₂ − u₁ and y₁ − u₂ must lie in the non-inert defect set W₁. This defines a strictly value-decreasing directed acyclic graph D on W₁ along which active sum sets are monotonically absorbed into the one-sided sink set S₁. A sink-weighted double-counting argument yields the bound |Y| ≤ (h(h + 1) − s₂(h − 2))/2 + ε^(′) (), which implies the universal non-asymptotic ceiling t(S) − e(S) ≤ C(⌊d/2⌋, 2) + d () and, for every h ≥ 3, forces equality |Y| = C(h + 1, 2) + ε^(′) to have S₂ ⊆ {c/2}, |S₁| = h, and S₁ a Sidon set with S₁ + S₁ ⊆ Y; in particular S₂ = ∅ when ε^(′) = 0. Conversely, at the exact threshold h = 2 where the penalty s₂(h − 2) vanishes, we construct an explicit height-4 family with S₂ ≠ ∅ attaining |Y| = 3 = C(3, 2), and pair with self-contained height-3 Sidon families to lock lim_(d → ∞)T_(max)^(tri)(d)/d² = 1/8 with the exact parity-split convergence rate |T_(max)^(tri)(d)/d² − 1/8| ≤ 5/(4d) − 2/d² for even d ≥ 4 and |T_(max)^(tri)(d)/d² − 1/8| ≤ 3/(2d) − 27/(8d²) for odd d ≥ 5 (in particular ≤ 3/(2d) for all d ≥ 4 and ≤ 5/(4d) for even d, with the 3/(2d) coefficient forced by the odd Sidon lower bound). The sink-ceiling algebra, the explicit parity-split rate bound, all 4,106 numerical semigroups of genus 1 ≤ g ≤ 14 (under --full; genus ≤ 12 by default), the optimal-center boundary audits, and all witness families are checked by a standalone pure-integer and rational verifier.

Open question. Open: Does the 1/8 asymptotic constant extend to all k-fold multiples m = km₀ (k ≥ 2) when U_(≥ 2)⁻(C₀^(*)) ≠ ∅ (non-tri-level semigroups), and does the 1/8 tri-level ceiling remain valid when m₀ ∈ S {0} is a non-multiplicity reference element (where y > c can occur)? Start here: Two concrete entry points are immediately testable: (i) for general k = 2, a natural first mixed regime to test is d_(2m₀) = 8 or 10 with |U_(≥ 2)⁻| ≥ 2 and |U₁⁻| ≥ 4, testing whether escaping cross-differences into U_(≥ 2)⁻ can beat …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_cross-closure-digraph-acyclicity-exact-1.pdf |  | `54b56cc5e2dd9db7a36c591f8d530c7adca3e45549c05f04b053f7e95ae236cd` | [Zenodo](https://zenodo.org/records/25709287/files/Jung_2026_cross-closure-digraph-acyclicity-exact-1.pdf?download=1) |
| cross-closure-digraph-acyclicity-exact-1-reproduction-1.0.7.zip |  | `4f8b17376f1abec585f1686a9f86cc0e85259e105728cf1836853402cc759297` | [Zenodo](https://zenodo.org/records/25709287/files/cross-closure-digraph-acyclicity-exact-1-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_trilevel18.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_trilevel18.py` (-ISB, -ISBO): `ALL VERIFICATIONS PASSED.`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25709287](https://doi.org/10.5281/zenodo.25709287) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25702470](https://doi.org/10.5281/zenodo.25702470) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25696680](https://doi.org/10.5281/zenodo.25696680) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25689400](https://doi.org/10.5281/zenodo.25689400) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25672274](https://doi.org/10.5281/zenodo.25672274) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25648797](https://doi.org/10.5281/zenodo.25648797) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25551018](https://doi.org/10.5281/zenodo.25551018) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25526548](https://doi.org/10.5281/zenodo.25526548) |

## Cite

```bibtex
@misc{jung25526547,
  author = {Jung, Henry Chan},
  title = {Cross-Closure Digraph Acyclicity and the Exact One-Eighth Constant for Tri-Level Numerical Semigroups},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25709287}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
