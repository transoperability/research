# The Nordhaus–Gaddum Conjecture for Normalized Algebraic Connectivity Holds for Every n ≥ 31

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-28 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25705163](https://doi.org/10.5281/zenodo.25705163) · [All versions: 10.5281/zenodo.25620549](https://doi.org/10.5281/zenodo.25620549) · [Zenodo record](https://zenodo.org/records/25705163)

**Keywords:** normalized Laplacian, algebraic connectivity, Nordhaus-Gaddum inequality, spectral graph theory, computer-assisted proof, extremal graphs, B2AGI, Transoperability, Theory of Transoperability, ToT, Nordhaus--Gaddum inequality

## Abstract

Let λ₂(G) denote the second smallest eigenvalue of the normalized Laplacian ℒ(G) = D^(−1/2)LD^(−1/2) of an n-vertex simple graph G (with diagonal entry 0 at isolated vertices). Sun, Zhang, and Das (arXiv:2612.39064v1, 2026) proved that for all n ≥ 488, max {λ₂(G), λ₂(Ḡ)} ≥ 2/(n − 1), with equality if and only if G ≅ K₁ ∨ (2K_(s)) or K₁ ∪ K_(s, s) (n = 2s + 1). This settles for n ≥ 488 their Conjecture 1, which is Conjecture 3.3 (p. 7) of Faught, Kempton, and Knudson (Appl. Math. Comput. 480 (2024) 128920; arXiv:2304.01979); note that their Conjecture 1.1 (n ≥ 2) fails at n = 4 (P₄). Meng and Zhang (arXiv:2612.41195, December 24, 2026) proved the conjecture at every order n ≥ 5, showing that equality is unattainable at even orders (where the exact minimum lies between 2/(n − 1) and 2/(n − 2)) and determining the second extremal value. The present paper gives an independent proof for every n ≥ 31 with the same odd-order extremal characterization, by a different route: a shifted-cube improvement of Lemma 3.4 of together with an exact integer box-cover certificate. First, replacing the distance bound in inequality (2) of Lemma 3.4 (p. 10 of) with the exact BFS-layer distance dist_(H)(j, v₀) preserves the leading constant 4/27 (and agrees with at s = 1) while improving the lower-order terms, yielding the shifted-cube envelope (4/27)(s + 7/4)³ and closing all n ≥ 238 by the route of. Second, for all 207 orders 31 ≤ n ≤ 237, an exact integer-arithmetic box cover over the continuous eigenfunction parameters (x_(max), α) ∈ [0, 1/2] × [0, 1] certifies that no counterexample graph exists (verified independently in Python and ISO C99 for 32 ≤ n ≤ 237; at n = 31 the 60 × 120 grid does not close, but the grid N_(X) = 240, N_(A) = 480 does). Third, on Remark 4.3 of we record exact numerical inequalities suggesting smaller constants in Theorem 1.3; no proof of those constants is claimed. Fourth, exact rational LDL^(⊤) checks verify all labelled both-connected graphs at n = 4, 5, 6 (12,432, and 20,640 graphs, respectively). Small-n status: Faught–Kempton–Knudson checked n ≤ 9 numerically; the exploratory floating-point search is not included in the accompanying archive. The range 7 ≤ n ≤ 30 is proved by Meng and Zhang and remains open only for the independent certificate route of this paper.

Open question. Conjecture 1 of [cited in the paper] (FKK Conjecture 3.3, p. 7) and its extremal characterization hold for every n ≥ 31 (n ≥ 238 by the shifted-cube closed form in Theorem (in the paper); 31 ≤ n ≤ 237 by the exact integer box cover in Theorem (in the paper)). Exact LDL^(⊤) checks settle n = 5, 6 (and confirm P₄ fails at n = 4).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_normalized-ng-connectivity.pdf |  | `34ae447107115ab65315c5b313f833feba914396a48b3f741e1046eeab4b5e84` | [Zenodo](https://zenodo.org/records/25705163/files/Jung_2026_normalized-ng-connectivity.pdf?download=1) |
| normalized-ng-connectivity-reproduction-1.0.5.zip |  | `8fc66ad99d50e7fefd790803b718ad059916ca963b3a61642f6e005461d3b7ff` | [Zenodo](https://zenodo.org/records/25705163/files/normalized-ng-connectivity-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `szd_2612_39064_ng.lean`: `'NormalizedAlgebraicConnectivityNG.sylvester_n5_eight_representatives' depends on axioms: [propext]`
- `verify_szd_2612_39064.c` (-O0, -O3): `VERDICT PASS_ALL`
- `check_independent_szd.py` (-ISB, -ISBO): `SUMMARY 12/12 PASS`
- `check_n31_second_impl.py` (-ISB, -ISBO): `CHECK N31_240x480 PASS sig=116211`
- `verify_szd_2612_39064.py` (-ISB, -ISBO): `VERDICT PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25705163](https://doi.org/10.5281/zenodo.25705163) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25701888](https://doi.org/10.5281/zenodo.25701888) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25695753](https://doi.org/10.5281/zenodo.25695753) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25687825](https://doi.org/10.5281/zenodo.25687825) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25676389](https://doi.org/10.5281/zenodo.25676389) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25620550](https://doi.org/10.5281/zenodo.25620550) |

## Cite

```bibtex
@misc{jung25620549,
  author = {Jung, Henry Chan},
  title = {The Nordhaus–Gaddum Conjecture for Normalized Algebraic Connectivity Holds for Every n ≥ 31},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25705163}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
