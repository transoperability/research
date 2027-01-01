# Finite-Range Certification of Parity Breakpoint Offset, Second-Regime Run Length, and Higher-Width Zero Plateaus for T = ⟨ S, e ⟩ on wR = 0

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25817535](https://doi.org/10.5281/zenodo.25817535) · [All versions: 10.5281/zenodo.25472396](https://doi.org/10.5281/zenodo.25472396) · [Zenodo record](https://zenodo.org/records/25817535)

**Keywords:** numerical semigroups, canonical ideal, colon ideal, trace ideal, Apery set, parity law, breakpoint offset, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

We certify, within explicit finite parameter ranges, three structural patterns along the left-only boundary w_(R) = 0 for the enlarged numerical semigroup T_(w_(L), m, p_(L)) = ⟨e, x − w_(L), …, x⟩ = S_(w_(L), m, p_(L)) + eℕ, where S_(w_(L), m, p_(L)) = ⟨x − w_(L), …, x⟩, d = 2 + w_(L)m, x = p_(L)d + 2, a = x − w_(L), and e = x − d < a is the multiplicity of T (e ∉ S). Writing K = K(T) for the standard canonical ideal and I = (T: K) for its colon ideal (not the usual conductor [F(T) + 1, ∞)), the checked invariant is Δ(T) = |(K + I) I|. First, for (w_(L), k, m_(k)) ∈ {(3, 4, 4p_(L) − 1), (4, 3, 3p_(L) − 1)} and p_(L) ∈ {6, …, 12}, the vertical offset at j_(b) = ⌊(p_(L) − 1)/2⌋ + 1 satisfies Δ(T_(m_(k) − j_(b))) − j_(b)σ(k, p_(L)) = (1 + 2(p_(L) mod 2))p_(L). Second, the second linear regime at slope σ(k + 2, p_(L)) = σ(k, p_(L)) + 4p_(L) persists for L₂(p_(L)) = ⌊p_(L)/2⌋ − 1 steps and terminates in a linear drop of 2p_(L) + 2 (w_(L) = 3) or p_(L) + 2 (w_(L) = 4). Third, for w_(L) ∈ {6, 7, 8} and p_(L) ∈ {6, 7, 8}, the initial zero plateau Δ(T_(m)) = 0 on m₀ = ⌊p_(L)/2⌋ + 1 ≤ m ≤ p_(L), its left edge Δ(T_(m₀ − 1)) = 1 + 2(p_(L) mod 2), and the right cliff Δ(T_(p_(L) + 1)) = w_(L)(p_(L)² − 1) − p_(L) all hold. A pure-integer, division-free script (sys only, finite sentinel inf = 10¹⁸) certifies 125/125 checks (37 + 37 + 51), with its shifted control (--negative) yielding 0/125. We do not identify Δ(T) = 0 with the nearly Gorenstein property.

Open question. Closed-form exit drop for general w_(L). Our certified values give 2p_(L) + 2 for w_(L) = 3 and p_(L) + 2 for w_(L) = 4 at s = L₂(p_(L)) + 1. Determine the exact drop formula for general w_(L) ≥ 5 and relate it to the index k of the nearest zero m_(k).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-parity-breakpoint-law-second-regime-reproduction-1.0.1.zip |  | `7b71a58ebdd73e3f0bf5aecaa8447e22e2225befcc8bc463a414fd262c46c41e` | [Zenodo](https://zenodo.org/records/25817535/files/exact-parity-breakpoint-law-second-regime-reproduction-1.0.1.zip?download=1) |
| Jung_2026_exact-parity-breakpoint-law-second-regime.pdf |  | `9545ffb7f5d6c6c5c4e7ceea14fed0c76569d2e98a0d16fe79a1b93ed606bcb6` | [Zenodo](https://zenodo.org/records/25817535/files/Jung_2026_exact-parity-breakpoint-law-second-regime.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_parity_breakpoint.py` (-ISB, -ISBO): `VERIFICATION: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25817535](https://doi.org/10.5281/zenodo.25817535) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472397](https://doi.org/10.5281/zenodo.25472397) |

## Cite

```bibtex
@misc{jung25472396,
  author = {Jung, Henry Chan},
  title = {Finite-Range Certification of Parity Breakpoint Offset, Second-Regime Run Length, and Higher-Width Zero Plateaus for T = ⟨ S, e ⟩ on wR = 0},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25817535}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
