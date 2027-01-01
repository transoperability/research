# Peetre K-Functional Representation of the Identity-Testing Hiding Capacity

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25820900](https://doi.org/10.5281/zenodo.25820900) · [All versions: 10.5281/zenodo.25820899](https://doi.org/10.5281/zenodo.25820899) · [Zenodo record](https://zenodo.org/records/25820900)

**Keywords:** identity testing, Peetre K-functional, hiding capacity, instance-optimal testing, Lagrangian duality, Bernstein polynomial, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In arXiv:2612.38951, Xiaochuan Zhang establishes instance-optimal discrete identity testing at every distance ε and confidence δ ≤ 1/3 via the hiding capacity V(q, m), and asks in Section 8 how V(q, m) relates to the Peetre K-functional K(q_(≥ 2), t) between ℓ₁ and ℓ₂ introduced by Blais, Canonne, and Gur (2019). We resolve this question with four theorems and one sample-complexity corollary: (1) a universal integral transform recovering ∑_i=0^n-1 f(w_i) from K^(′)(w, t) for every C¹ function f on [w_(n − 1), ∞) with f(u)/u² → 0; (2) simultaneous exact representations of all ℓ_(p) functionals (0 < p < 2), uniting ℓ₁, Valiant–Valiant’s ℓ_(2/3) bulk, and Zhang’s ℓ_(3/2) tail as moments of K^(′); (3) an exact dual representation of V(q, m) via envelope cancellation with zero constant loss; (4) a direct continuous K-functional hiding program 𝒱_(K)(q_(≥ 2), m) obeying the universally sharp bounds (3/4)^(3/4)V(q, m) < 𝒱_(K)(q_(≥ 2), m) < V(q, m) and V(q, 2m) < 𝒱_(K)(q_(≥ 2), m) < V(q, m) for every q with q₂ > 0 and every m > 0; and (5) sample-complexity equivalence (1)/(2) N ≤ N_K ≤ N for 0 < ε < 1/2 and 0 < δ ≤ 1/3, with zero constant-factor loss inside ε.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_peetre-k-functional-representation-identity-testing.pdf |  | `329dafeb334d081db6d81acd8e7fca6184f21d7fa732743d29b78e1743b0881d` | [Zenodo](https://zenodo.org/records/25820900/files/Jung_2026_peetre-k-functional-representation-identity-testing.pdf?download=1) |
| peetre-k-functional-representation-identity-testing-reproduction-1.0.0.zip |  | `33d913f6fcdc1f05d07e8cbe10ce20e5ed9a05c452e820b292de3e995ca306a7` | [Zenodo](https://zenodo.org/records/25820900/files/peetre-k-functional-representation-identity-testing-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_zhang_2612_38951.c` (-O0, -O3): `STATUS=PASS_ALL`
- `verify_zhang_2612_38951.lean`: `'ZhangPeetreKFunctional.thm16_monotone_w_and_h_core' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_zhang_2612_38951.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820900](https://doi.org/10.5281/zenodo.25820900) |

## Cite

```bibtex
@misc{jung25820899,
  author = {Jung, Henry Chan},
  title = {Peetre K-Functional Representation of the Identity-Testing Hiding Capacity},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820900}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
