# Periodic and Resonant Anti-Canonical Gap Laws on the Left-Only Boundary (wL ∈ {3,4}, wR = 0)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25828646](https://doi.org/10.5281/zenodo.25828646) · [All versions: 10.5281/zenodo.25523791](https://doi.org/10.5281/zenodo.25523791) · [Zenodo record](https://zenodo.org/records/25828646)

**Keywords:** numerical semigroups, canonical trace ideal, anti-canonical ideal, Apery set, periodicity, resonant spikes, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

We study the Apéry-representative anti-canonical-gap slice 𝒢_(I)(S) = {r ∈ {0, …, e − 1}: t_(r) ≤ a_(r) < i_(r)} for the left-only boundary family of numerical semigroups S = ⟨e, x − w_(L), …, x⟩ (w_(R) = 0, d = 2 + w_(L)m, x = p_(L)d + 2, e = x − d) at widths w_(L) = 3 and w_(L) = 4, and extend the empirical parity check through w_(L) = 10. Here I(S) = (S: K(S)) denotes the anti-canonical ideal (distinct from the conductor D(S) = (S: ℕ)) and tr (K(S)) = K(S) + I(S) denotes the canonical trace ideal. Using a self-contained, pure-integer dual-mode verifier importing only sys, we certify closed-form piecewise laws across all p_(L) ∈ {5, 6, 7, 8, 9} (465/465 checks) and verify the unified parity pattern for w_(L) ∈ {5, 6, 7, 8, 9, 10} and p_(L) ∈ {5, 6, 7} (1,062/1,062 checks spanning 1,431 instances; 1,527/1,527 total). On the tested grid, the even width w_(L) = 4 is purely periodic from m = 1, with exact (minimal) period T₄(p_(L)) = 2p_(L) − 1 and no resonant spikes (165/165), whereas the odd width w_(L) = 3 exhibits a k-independent off-resonance cycle of quasi-period T₃(p_(L)) = 3p_(L) − 1 (285/285) punctuated by resonant singleton-shell spikes (max_(q)|𝒢_(I, q)(S)| = 1) at m = 2p_(L) + k(3p_(L) − 1) with linearly growing count 2p_(L) − 4 + k(3p_(L) − 3) (15/15). Together with the previously certified cases w_(L) ∈ {1, 2}, these results document a consistent even–odd parity contrast on the left-only boundary for w_(L) ≤ 10.

Open question. Open questions: First, analytic proofs of Propositions 1–3 for all p_(L) ≥ 5, all m ≥ 1, and all w_(L) ≥ 1 remain open. Second, whether the parity-unified formulas of Proposition 3 continue to hold for w_(L) ≥ 11 has not yet been tested (not found in a limited search of companion notes). Third, whether a two-sided boundary (w_(R) ≥ 1) suppresses or splits the odd-w_(L) resonant singleton spikes remains unexplored.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_periodic-resonant-anti-canonical-gap-laws.pdf |  | `2a02b09b23b84ce740b7c28afd90a8e860b5da55c82fa5e43e84357a98924a2e` | [Zenodo](https://zenodo.org/records/25828646/files/Jung_2026_periodic-resonant-anti-canonical-gap-laws.pdf?download=1) |
| periodic-resonant-anti-canonical-gap-laws-reproduction-1.0.3.zip |  | `fc8176ed0e9592f9a1994d49d7a40077a3d09cd28138b76658e7c6e9cf0a7f2e` | [Zenodo](https://zenodo.org/records/25828646/files/periodic-resonant-anti-canonical-gap-laws-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_25469537_wr0_wl34.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-31 | [10.5281/zenodo.25828646](https://doi.org/10.5281/zenodo.25828646) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678194](https://doi.org/10.5281/zenodo.25678194) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547370](https://doi.org/10.5281/zenodo.25547370) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25523792](https://doi.org/10.5281/zenodo.25523792) |

## Cite

```bibtex
@misc{jung25523791,
  author = {Jung, Henry Chan},
  title = {Periodic and Resonant Anti-Canonical Gap Laws on the Left-Only Boundary (wL ∈ {3,4}, wR = 0)},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25828646}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
