# The Nordhaus–Gaddum Conjecture for Normalized Algebraic Connectivity Holds for Every n ≥ 32, with Lower-Order Constants in the Large-n Regime

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25620550](https://doi.org/10.5281/zenodo.25620550) · [All versions: 10.5281/zenodo.25620549](https://doi.org/10.5281/zenodo.25620549) · [Zenodo record](https://zenodo.org/records/25620550)

**Keywords:** normalized Laplacian, algebraic connectivity, Nordhaus-Gaddum inequality, spectral graph theory, computer-assisted proof, extremal graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let λ₂(G) denote the second smallest eigenvalue of the normalized Laplacian ℒ(G) = D^(−1/2)LD^(−1/2) of an n-vertex simple graph G (with diagonal entry 0 at isolated vertices). Sun, Zhang, and Das (arXiv:2612.39064v1, 2026) proved that for all n ≥ 488, max {λ₂(G), λ₂(Ḡ)} ≥ 2/(n − 1), with equality if and only if G ≅ K₁ ∨ (2K_(s)) or K₁ ∪ K_(s, s) (n = 2s + 1). This settles for n ≥ 488 their Conjecture 1, which is Conjecture 3.3 (p. 7) of Faught, Kempton, and Knudson (arXiv:2304.01979); note that Faught–Kempton–Knudson’s Conjecture 1.1 (n ≥ 2) fails at n = 4 (P₄). We lower the proved threshold from n ≥ 488 to every n ≥ 32 with the same extremal characterization. First, replacing the distance bound in inequality (2) of Lemma 3.4 (p. 10 of) with the exact BFS-layer distance dist_(H)(j, v₀) preserves the leading constant 4/27 (and agrees with at s = 1) while improving the lower-order terms, yielding the shifted-cube envelope (4/27)(s + 7/4)³ and closing all n ≥ 238 by the route of. Second, for all 206 orders 32 ≤ n ≤ 237, an exact integer-arithmetic box cover over the continuous eigenfunction parameters (x_(max), α) ∈ [0, 1/2] × [0, 1] certifies that no counterexample graph exists (verified independently in Python and ISO C99; the grid method does not close at n = 31). Third, addressing Remark 4.3 (p. 18) of on optimizing the constants in Theorem 1.3, we give a new lemma under the hypothesis λ₂ ≤ 1/100 (in place of λ₂ ≤ 1/8 in Lemma 4.1), yielding explicit constants c = 15 for n ≥ 2⁹⁶ and c = 8 for n ≥ 10⁴⁸ (versus c = 58 in). Fourth, exact rational LDL^(⊤) checks verify all labelled both-connected graphs at n = 4, 5, 6 (12,432, and 20,640 graphs, respectively). Small-n status: Faught–Kempton–Knudson checked n ≤ 9 numerically; our floating-point sweep covers n ≤ 10 as evidence only; 7 ≤ n ≤ 31 remains open without a proof.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_normalized-ng-connectivity.pdf](Jung_2026_normalized-ng-connectivity.pdf) | 108,834 | `a0e393b932708d6f3765c4b4c7b9157b7e608f6ab4a462fde2f456c4dd3e48ab` | [Zenodo](https://zenodo.org/records/25620550/files/Jung_2026_normalized-ng-connectivity.pdf?download=1) |
| normalized-ng-connectivity-reproduction-1.0.0.zip | 151,772 | `376c6b51000102c4c7e7dffb17ab36d0203ba3d3371a0b0d9ff132d27a2b9cae` | [Zenodo](https://zenodo.org/records/25620550/files/normalized-ng-connectivity-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `szd_2612_39064_ng.lean`: `'NormalizedAlgebraicConnectivityNG.sylvester_n5_all_216_pairs_verified' depends on axioms: [propext]`
- `verify_szd_2612_39064.c` (-O0, -O3): `VERDICT PASS_ALL`
- `check_independent_szd.py` (-ISB, -ISBO): `SUMMARY 12/12 PASS`
- `verify_szd_2612_39064.py` (-ISB, -ISBO): `VERDICT PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25620550](https://doi.org/10.5281/zenodo.25620550) |

## Cite

```bibtex
@misc{jung25620549,
  author = {Jung, Henry Chan},
  title = {The Nordhaus–Gaddum Conjecture for Normalized Algebraic Connectivity Holds for Every n ≥ 32, with Lower-Order Constants in the Large-n Regime},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25620550}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
