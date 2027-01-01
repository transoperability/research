# Rational Operator Shifts R(T)=f(T)h(T)^(-1) and Resolvent Transforms in Krylov–Quotient Factorizations

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25601932](https://doi.org/10.5281/zenodo.25601932) · [All versions: 10.5281/zenodo.25313984](https://doi.org/10.5281/zenodo.25313984) · [Zenodo record](https://zenodo.org/records/25601932)

**Keywords:** Krylov-quotient factorization, rational operator shift, Möbius transform, resolvent pullback, spectral minimal polynomial, B2AGI, Transoperability, Theory of Transoperability, ToT, Krylov--quotient factorization, M\"obius transform

## Abstract

We study rational operator transforms R(T) = f(T)h(T)⁻¹ of Krylov annihilators (vector annihilators p_(T, v) as in) over an arbitrary field F, where gcd (h, p_(T, v)) = 1. Recall that a polynomial shift g(T) can strictly shrink the cyclic subspace, preserving 𝒦(g(T), v) = 𝒦(T, v) when g separates the distinct roots of p_(T, v) over a splitting field and satisfies g^(′)(λ) ≠ 0 at every repeated root λ. We prove three exact structural theorems: (1) every non-degenerate Möbius transform M(T) = (aT + bI)(cT + dI)⁻¹ (ad − bc ≠ 0, gcd (cx + d, p_(T, v)) = 1) preserves the full Krylov subspace 𝒦(M(T), v) = 𝒦(T, v) and degree m = deg p_(T, v), with explicit reciprocal-shift minimal annihilator m_(M)(y) = monic ((a − cy)^(m)p_(T, v)((dy − b)/(a − cy))); (2) for general coprime R(x) = f(x)/h(x) with gcd (h, p_(T, v)) = 1, 𝒦(R(T), v) ⊆ 𝒦(T, v) and m_(R)(y) = p_(R(T), v)(y) is the minimal-degree monic polynomial whose homogenization m̃_(R)(U, V) = V^(d)m_(R)(U/V) satisfies p_(T, v)(x) ∣ m̃_(R)(f(x), h(x)) in F[x], contrasting resolvent non-collapse on Jordan blocks J_(m)(0) (dim = m) against x^(k)-collapse (⌈m/k⌉) and characterizing collapse for squarefree split p_(T, v) via |R(Spec)|; and (3) when gcd (h, χ_(T)) = 1, every T-invariant subspace W ≤ F^(n) is R(T)-invariant with R(T)=R(T) and p_R(T),v| p_R(T),v, whereas local coprimality gcd (h, p_(T, v)) = 1 alone permits h(T) to be globally singular on F^(n). All claims are verified by a pure-integer Python suite (38 test cases over 𝔽₃, 𝔽₅, 𝔽₇, including 2/2 negative controls, zero floats, dual-mode invariant).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_rational-operator-shifts-resolvent-transforms-krylov.pdf](Jung_2026_rational-operator-shifts-resolvent-transforms-krylov.pdf) | 129,514 | `2e7b107d6b0b2d5e03a65df2e5870f38a3d4b3004484ed72b56312943cb40c8d` | [Zenodo](https://zenodo.org/records/25601932/files/Jung_2026_rational-operator-shifts-resolvent-transforms-krylov.pdf?download=1) |
| rational-operator-shifts-resolvent-transforms-krylov-reproduction-1.0.2.zip | 142,064 | `3510ab8f5dcb96f24f8e20bb5f95781b022c1110aa9dd03cfded1ebd7786ac69` | [Zenodo](https://zenodo.org/records/25601932/files/rational-operator-shifts-resolvent-transforms-krylov-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `Jung_2026_rational-shift-krylov_1.0.2.tex`, `README.md`, `SHA256SUMS`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_rational_shift_krylov_20261215.py` (-ISB, -ISBO): `RATIONAL_SHIFT_KRYLOV_PASS total=38 T1=19 T2=14 T3=3 boundary=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25601932](https://doi.org/10.5281/zenodo.25601932) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548086](https://doi.org/10.5281/zenodo.25548086) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25313985](https://doi.org/10.5281/zenodo.25313985) |

## Cite

```bibtex
@misc{jung25313984,
  author = {Jung, Henry Chan},
  title = {Rational Operator Shifts R(T)=f(T)h(T)^(-1) and Resolvent Transforms in Krylov–Quotient Factorizations},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25601932}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
