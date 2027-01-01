# Zero-Amplification Non-Abelian Wreath-Product QFT and the Exact Adjacent-Transposition Depth of Move

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25406556](https://doi.org/10.5281/zenodo.25406556) · [All versions: 10.5281/zenodo.25406555](https://doi.org/10.5281/zenodo.25406555) · [Zenodo record](https://zenodo.org/records/25406556)

**Keywords:** quantum Fourier transform, wreath products, symmetric group, oblivious amplitude amplification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Rajakumar, Rathore, and Zhou (arXiv:2612.17325v1, 10 December 2026, Section 5) asked whether their inductive coset-erasure quantum Fourier transform (QFT) over the symmetric group S_(n) extends to wreath products and whether the sequential ladder depth of the Move_(m) primitive can be reduced. He (10.5281/zenodo.25116201, 12 December 2026) resolved the cyclic case C_(k)≀S_(n) using O(√(km)) oblivious amplitude-amplification (AA) rounds per step. We prove two complementary exact results strictly beyond the cyclic setting. First, for every finite group G (abelian or non-abelian), factoring along the intermediate subgroup G≀S_(m − 1) ⊂ (G × (G≀S_(m − 1))) ⊂ G≀S_(m) allows a coherent inverse transform QFT_(G)^(†) to erase the entire base-group coset digit deterministically in zero AA rounds, keeping the AA branching probability identically 1/m—independent of |G|, |Ĝ|, and d_(max)(G). The gate complexity drops from naive O(√(|G|) n^5/2polylog(n/ε)) to n ⋅ C(QFT_(G)) + O(n^(5/2)(polylog (n/ϵ) + log d_(max)(G) + log |Ĝ|)), eliminating a √(k!) factor for iterated wreath products S_(k)≀S_(n). Second, we establish an exact parallel-depth lower bound for Move_(m): any circuit of disjoint adjacent transpositions implementing a left transversal of S_(m − 1) ⊂ S_(m) requires total depth at least m − 1, proving that total adjacent-transposition depth cannot be halved. A midpoint factorization (j, …, m) = g_(j) ⋅ τ_(m) (c = ⌈m/2⌉) matches this lower bound exactly on total depth while strictly halving the controlled Young-rotation depth from m − 1 to ⌊m/2⌋. Every algebraic identity is backed by an exact rational standard-library Python verifier (499/499 checks, zero floating-point operations, including S₃≀S₃ matrices over Q(√(3))) and a companion pure-Init Lean 4 formalization (9/9 theorems, zero sorryAx, externally certified). No prior non-Abelian or |G|-independent wreath-product QFT proof was found in arXiv, OpenAlex, or Zenodo (searched 18 December 2026; Google Scholar and MathSciNet were not searched).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_nonabelian-wreath-qft.pdf](Jung_2026_nonabelian-wreath-qft.pdf) | 117,858 | `8a27b8992d676b9605c86057d1f21823fc6254094ae17e095c998d0852163b9b` | [Zenodo](https://zenodo.org/records/25406556/files/Jung_2026_nonabelian-wreath-qft.pdf?download=1) |
| nonabelian-wreath-qft-reproduction-1.0.0.zip | 137,812 | `f945b13b1f08861644d2bfea93aeba6b1afb08937788fc73037cb05f94ecffee` | [Zenodo](https://zenodo.org/records/25406556/files/nonabelian-wreath-qft-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `NonAbelianWreathQFTAndMoveDepthAddendum.lean`: `'NonAbelianWreathQFT.thm_depth2_cannot_map_m_to_1' depends on axioms: [propext, Quot.sound]`
- `verify_nonabelian_wreath_qft_and_move_depth_addendum.py` (-ISB, -ISBO): `TOTAL_EXACT_CHECKS: 499 / 499 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406556](https://doi.org/10.5281/zenodo.25406556) |

## Cite

```bibtex
@misc{jung25406555,
  author = {Jung, Henry Chan},
  title = {Zero-Amplification Non-Abelian Wreath-Product QFT and the Exact Adjacent-Transposition Depth of Move},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25406556}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
