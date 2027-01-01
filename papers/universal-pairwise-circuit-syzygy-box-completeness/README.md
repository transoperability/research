# Universal Pairwise-Circuit Syzygy-Box Completeness, O(s) Bipartite Conformal Circuit Rounding, and Full Palindromic Set Equality for Arbitrary Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25677732](https://doi.org/10.5281/zenodo.25677732) · [All versions: 10.5281/zenodo.25453067](https://doi.org/10.5281/zenodo.25453067) · [Zenodo record](https://zenodo.org/records/25677732)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, universal pairwise-circuit syzygy-box completeness, bipartite conformal circuit rounding, full palindromic set equality, numerical semigroups

## Abstract

Let a = (a₀, …, a_(s − 1)) ∈ ℤ_(≥ 1)^(s) be an arbitrary primitive tuple (gcd (a₀, …, a_(s − 1)) = 1) in any dimension s ≥ 2, generating the positive numerical semigroup S₊(a) = {a ⋅ v: v ∈ ℤ_(≥ 1)^(s)}. For a positive integer cap vector V ∈ ℤ_(≥ 1)^(s), let B(V) = _i=0^s-1 1, …, V_i, S_(V)(a) = {a ⋅ v: v ∈ B(V)}, Σ_(V)(a) = a ⋅ V, and Σ₁(a) = a ⋅ 1. Earlier exact box-completeness theorems require special structural hypotheses on a—such as arithmetic or almost-arithmetic progressions, gluing trees, s = 3 Herzog syzygies, or M-matrix minimal-syzygy dominance—and we exhibit explicit four-generator non-M-matrix tuples (a = (6, 7, 8, 9) and a = (6, 7, 9, 10)) where minimal-syzygy caps V = c_(min) fail palindromic set equality and suffer integer chamber extinction. We remove every structural restriction on a. Defining the pairwise-circuit margin Δ_(q)(a):= ∑_(p ≠ q)a_(p)/gcd (a_(p), a_(q)) (0 ≤ q ≤ s − 1), we prove an Elementary Bipartite Conformal Circuit Decomposition showing that any rational kernel vector z ∈ ker_(ℚ)(a) decomposes into at most s − 1 sign-consistent pairwise circuits C_pq = a_qg_pq e_p - a_pg_pq e_q forming a bipartite forest on I₊ × I₋. Flooring the circuit coefficients relative to a rational anchor x^(*) yields a strongly polynomial O(s) rounding algorithm—independent of N, V, and the Frobenius number—that proves full palindromic set equality S_(V)(a) = S₊(a) ∩ (Σ_(V)(a) + Σ₁(a) − S₊(a)) for every primitive tuple a ∈ ℤ_(≥ 1)^(s) whenever V_(i) ≥ Δ_(i)(a) for all i and _V(a) - _1(a) ≥ 2 ∑_i=0^s-1 (Δ_i(a) - 1) a_i (unconditionally whenever V_(i) ≥ 2Δ_(i)(a) − 1), together with a quantitative sub-threshold proximity theorem and full-rank Lorentz cut-cone witness lifts. A standalone pure-Python exact rational verifier certifies 6,950 witnesses across s = 2, 3, 4, 5, 6 in at most s − 1 steps with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-pairwise-circuit-syzygy-box-completeness-reproduction-1.0.2.zip |  | `4aa4a6446fbdaa2968e788f0dcad9a8c26d49e108f3e0211540227b2b9bfa1c9` | [Zenodo](https://zenodo.org/records/25677732/files/universal-pairwise-circuit-syzygy-box-completeness-reproduction-1.0.2.zip?download=1) |
| Jung_2026_universal-pairwise-circuit-syzygy-box-completeness.pdf |  | `11a2db27a18af80b09c1c3a0734fd0b5919f33b2f4ccf64f272050701d48d149` | [Zenodo](https://zenodo.org/records/25677732/files/Jung_2026_universal-pairwise-circuit-syzygy-box-completeness.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_circuitbox_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_circuitbox_frob.py` (-ISB, -ISBO): `ALL 5 SUITES PASSED (0 floats, 0 asserts, exact Fraction arithmetic)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677732](https://doi.org/10.5281/zenodo.25677732) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25492742](https://doi.org/10.5281/zenodo.25492742) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25453068](https://doi.org/10.5281/zenodo.25453068) |

## Cite

```bibtex
@misc{jung25453067,
  author = {Jung, Henry Chan},
  title = {Universal Pairwise-Circuit Syzygy-Box Completeness, O(s) Bipartite Conformal Circuit Rounding, and Full Palindromic Set Equality for Arbitrary Numerical Semigroups},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677732}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
