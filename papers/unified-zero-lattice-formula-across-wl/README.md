# The Unified Zero-Lattice Formula for T = S + eN Across wL ∈ {5,…,10} and the Certified Second-Cycle Exit σ(k - 3, pL)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25825713](https://doi.org/10.5281/zenodo.25825713) · [All versions: 10.5281/zenodo.25474630](https://doi.org/10.5281/zenodo.25474630) · [Zenodo record](https://zenodo.org/records/25825713)

**Keywords:** numerical semigroups, Apéry set, canonical trace ideal, trace deficit, augmented semigroup, nearly Gorenstein, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

For integers w_(L) ≥ 5, m ≥ 1, and p_(L) ≥ 6, set d = 2 + w_(L)m, x = p_(L)d + 2, e = x − d, e₀ = x − w_(L), and S_(w_(L), m, p_(L)) = ⟨x − w_(L), …, x⟩. In Version 1.0.0, e was mistakenly called the multiplicity of S; because d > w_(L), one actually has 0 < e < e₀ = min (S {0}), so e ∉ S. In this corrected version we formulate the results for the augmented semigroup T_(w_(L), m, p_(L)) = ⟨e, x − w_(L), …, x⟩ = S_(w_(L), m, p_(L)) + eℕ, which has true multiplicity e and shares every residue-class minimum modulo e with S. We rigorously keep three quantities distinct: (1) Δ(T), (2) the deficit Δ_(e)(S) of C(S) versus tr(K(S)) taken modulo e, and (3) the deficit Δ_(e₀)(S) divided by e₀ = x − w_(L). On the finite domains stated in Theorems and, a standalone pure-integer verifier certifies 302/302 checks for Δ(T) (zero-lattice formula with s(w_(L)) = gcd (w_(L), 2) and second-cycle staircase for (w_(L), k) ∈ {(6, 7), (7, 8), (8, 9)}, p_(L) ∈ {6, 7, 8, 9}), together with 6/6 witness separations between Δ(T), Δ_(e)(S), and Δ_(e₀)(S) at (5, 33, 6) and (8, 75, 9), and 4/4 checks confirming that Δ = 0 is inequivalent to the Herzog–Hibi–Stamate nearly Gorenstein condition (312/312 total; 0/312 under --negative).

Open question. Does the zero-lattice formula for Δ(T) with s(w_(L)) = gcd (w_(L), 2) hold for all w_(L) ≥ 11, all r ≥ 1, and all p_(L) ≥ 6, and can Δ(T) = 0 be proved directly via Proposition (in the paper)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unified-zero-lattice-formula-across-wl-reproduction-1.0.1.zip |  | `9c0f2182c958b93b93a6bffe057e6ab055a884fd6861c5e4ef44e6c8ae8160ec` | [Zenodo](https://zenodo.org/records/25825713/files/unified-zero-lattice-formula-across-wl-reproduction-1.0.1.zip?download=1) |
| Jung_2026_unified-zero-lattice-formula-across-wl.pdf |  | `d2457798a5da35231d9052a6d4f42d300508bfa766be0c46c7f83656981ff16c` | [Zenodo](https://zenodo.org/records/25825713/files/Jung_2026_unified-zero-lattice-formula-across-wl.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq104.py` (-ISB, -ISBO): `TOTAL: 312/312 passing checks`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25825713](https://doi.org/10.5281/zenodo.25825713) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25474631](https://doi.org/10.5281/zenodo.25474631) |

## Cite

```bibtex
@misc{jung25474630,
  author = {Jung, Henry Chan},
  title = {The Unified Zero-Lattice Formula for T = S + eN Across wL ∈ {5,…,10} and the Certified Second-Cycle Exit σ(k - 3, pL)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25825713}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
