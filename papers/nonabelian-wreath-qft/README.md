# Zero-Amplification Non-Abelian Wreath-Product QFT and the Exact Adjacent-Transposition Depth of Move

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2026-12-31 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25833145](https://doi.org/10.5281/zenodo.25833145) · [All versions: 10.5281/zenodo.25406555](https://doi.org/10.5281/zenodo.25406555) · [Zenodo record](https://zenodo.org/records/25833145)

**Keywords:** quantum Fourier transform, wreath products, symmetric group, oblivious amplitude amplification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Rajakumar, Rathore, and Zhou (arXiv:2612.17325v1, 10 December 2026, Section 5) asked whether their inductive coset-erasure quantum Fourier transform (QFT) over the symmetric group S_(n) extends to wreath products and whether the sequential ladder depth of the Move_(m) primitive can be reduced. We prove two complementary exact results for arbitrary finite groups and parallel depth. First, for every finite group G (abelian or non-abelian), factoring along the intermediate subgroup G≀S_(m − 1) ⊂ (G × (G≀S_(m − 1))) ⊂ G≀S_(m) allows a coherent transform QFT_(G) to erase the entire base-group coset digit deterministically in zero AA rounds, keeping the AA branching probability identically 1/m—independent of |G|, |Ĝ|, and d_(max)(G). The gate complexity drops from naive O(√(|G|) n^5/2polylog(n/ε)) to n ⋅ C(QFT_(G), ϵ/n) + O(n^(5/2)(polylog (n/ϵ) + log d_(max)(G) + log |Ĝ|)), eliminating a √(k!) factor for iterated wreath products S_(k)≀S_(n). Second, we establish an exact parallel-depth lower bound for Move_(m): any circuit of disjoint adjacent transpositions implementing a left transversal of S_(m − 1) ⊂ S_(m) requires total depth at least m − 1, proving that total adjacent-transposition depth cannot be halved. A midpoint factorization (j, …, m) = g_(j) ⋅ τ_(m) (c = ⌈m/2⌉) uses at most ⌊m/2⌋ active controlled swaps on every branch (exactly m − 1 active swaps in total on branch j = 1, matching the lower bound there; note on even m, branch j = m has m total active swaps before cancellation); as a layered circuit its controlled part has depth ⌊m/2⌋ for even m and ⌊m/2⌋ + 1 for odd m ≥ 3 with ⌊m²/4⌋ total controlled activations; shifting the centre to c^(*) = ⌈m/2⌉ + 1 preserves that controlled depth while achieving total layered depth exactly m − 1 (with ⌊m²/4⌋ activations for even m and ⌊m²/4⌋ + 1 for odd m). Finite instances of the algebraic identities are checked by an exact rational standard-library Python verifier (992/992 checks, zero floating-point operations, including S₃≀S₃ matrices over Q(√(3))) and a companion pure-Init Lean 4 formalization (9/9 theorems, zero sorryAx, externally certified; unchanged since v1.0.5). Bruinsma–Posta–Stokvis–Grinko–Ozols (arXiv:2608.28573, Section 8) previously obtained QFT circuits for F≀S_(n) whose cost depends on the QFT over F and its representation registers, removing the |F| = poly(n) restriction; the contribution here is the zero-AA coset-erasure form with branching probability identically 1/m and n^(5/2) scaling in n.

Open question. (1) Over bounded-degree non-adjacent swap networks (hypercube or expander routing), what is the minimum circuit depth for a coherent Move_(m) transversal keeping O(log m) control overhead? (2) What are optimal explicit QFT_(G) gate counts for A_(k), SL₂(𝔽_(q)), and dihedral families in n ⋅ C(QFT_(G), ϵ/n)? Start here. Run with python3 -I -B to reproduce all 992/992 exact checks, starting from the S₃≀S₃ block over Q(√(3)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| zero-amplification-non-abelian-wreath-product-reproduction-1.0.9.zip |  | `689d7299af382e142e7b9b56787b3cc2561a63c0a99b360c2d7533cc7201ce55` | [Zenodo](https://zenodo.org/records/25833145/files/zero-amplification-non-abelian-wreath-product-reproduction-1.0.9.zip?download=1) |
| Jung_2026_zero-amplification-non-abelian-wreath-product.pdf |  | `38dfee10f4901453f6969280aba1e77cda50fb491013adfabc704d042a41f7dd` | [Zenodo](https://zenodo.org/records/25833145/files/Jung_2026_zero-amplification-non-abelian-wreath-product.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `NonAbelianWreathQFTAndMoveDepthAddendum.lean`: `'NonAbelianWreathQFT.thm_depth2_cannot_map_m_to_1' depends on axioms: [propext, Quot.sound]`
- `verify_nonabelian_wreath_qft_and_move_depth_addendum.py` (-ISB, -ISBO): `TOTAL_EXACT_CHECKS: 992 / 992 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2026-12-31 | [10.5281/zenodo.25833145](https://doi.org/10.5281/zenodo.25833145) |
| 1.0.8 | 2026-12-29 | [10.5281/zenodo.25727641](https://doi.org/10.5281/zenodo.25727641) |
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25715542](https://doi.org/10.5281/zenodo.25715542) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25697876](https://doi.org/10.5281/zenodo.25697876) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25695402](https://doi.org/10.5281/zenodo.25695402) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25687969](https://doi.org/10.5281/zenodo.25687969) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25683829](https://doi.org/10.5281/zenodo.25683829) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25679438](https://doi.org/10.5281/zenodo.25679438) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25672109](https://doi.org/10.5281/zenodo.25672109) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406556](https://doi.org/10.5281/zenodo.25406556) |

## Cite

```bibtex
@misc{jung25406555,
  author = {Jung, Henry Chan},
  title = {Zero-Amplification Non-Abelian Wreath-Product QFT and the Exact Adjacent-Transposition Depth of Move},
  year = {2026},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25833145}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
