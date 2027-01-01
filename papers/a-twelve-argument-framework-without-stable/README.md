# A twelve-argument framework without stable extensions whose semi-stable extensions are stable-realizable

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-28 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25709578](https://doi.org/10.5281/zenodo.25709578) · [All versions: 10.5281/zenodo.24990099](https://doi.org/10.5281/zenodo.24990099) · [Zenodo record](https://zenodo.org/records/25709578) · [한국어](README_KO.md)

**Keywords:** abstract argumentation, signatures, compact frameworks, semi-stable semantics, stage semantics, stable semantics, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Baumann, Dvořák, Linsbichler, Spanring, Strass and Woltran (2016, end of Section 6.2) conjectured that Σ_(sem)^(c) ∩ Σ_(stg)^(c) = Σ_(stb)^(c), where Σ_(σ)^(c) is the family of extension sets of frameworks in which every argument lies in some σ-extension. The inclusion ⊇ is elementary. A counterexample needs a semi-stable-compact realizer without stable extensions, and we show that such a realizer need not give one. The twelve-argument framework F₁₂ with 48 attacks has seven semi-stable extensions covering all arguments, no stable extension and 21 stage extensions; yet the framework H_(sym) attacking, in both directions, every pair of arguments that share no semi-stable extension has 114 attacks and stable and stage extensions both equal to sem(F₁₂). So sem(F₁₂) is not a counterexample. A program evaluating all 4,096 subsets checks these statements, and a case analysis explains them. On arguments 5o + r (o ∈ {0, 1}, r ∈ {0, …, 4}), the 90 loopless attacks form 18 orbits under 5o + r ↦ 5o + ((r + 1) mod 5); an enumeration of the 2¹⁸ = 262,144 invariant frameworks finds none whose admissible sets cover all arguments while it has no stable extension. Together with four intermediate sectors (4,608 frameworks) and seven additional cyclic-partition sectors on ten and eleven arguments (24,576 frameworks), all 12 cyclic sectors (291,328 cases total, counted sector by sector; the sectors overlap) likewise yield no such framework, and we prove that n = 6 is the exact minimum number of arguments separating tightness from clique-closure among antichains. The conjecture stays open.[1] [1] Programs and data: the ZIP attached to this paper’s Zenodo record;.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_a-twelve-argument-framework-without-stable.pdf |  | `9626f88d6b14212ba80dcb4c31cd3d4c8c1cdcaaef316cb0891cd93da2c4a2ce` | [Zenodo](https://zenodo.org/records/25709578/files/Jung_2026_a-twelve-argument-framework-without-stable.pdf?download=1) |
| a-twelve-argument-framework-without-stable-reproduction-1.0.7.zip |  | `386969a0232fde4a78a40567ef460c454edfa201e67b2cb63e00276c6bdfd5b6` | [Zenodo](https://zenodo.org/records/25709578/files/a-twelve-argument-framework-without-stable-reproduction-1.0.7.zip?download=1) |

## Machine check before release

- `sector_recount.py` (-ISB, -ISBO): `z5_bits=18 checked=262144 no_stb=163608 adm_cover_hits=0`
- `af_witness_check.py` (-ISB, -ISBO): `sem_compact True sem_eq_prf True sem_eq_stg True`
- `verify_v02_baumann_tightness_gate.py` (-ISB, -ISBO): `ARGUMENTATION_TIGHTNESS_PASS f12_sem=7(stb=0,stg=21) hsym_edges=114(stb=7,stg=7,eq_f12_sem=1) z5_n10_sector_2pow18=26214`
- `verify_v02_extensions_101.py` (-ISB, -ISBO): `EXTENSIONS_101_PASS h6_edges=9(stb=3,sem=3,stg=3,tight=1,clique_closed=0,hsym_stb=4) padded=[(13, 7, 21), (14, 7, 21)] e`
- `verify_v02_extensions_102.py` (-ISB, -ISBO): `EXTENSIONS_102_PASS hsym_archive_eq=114 tight_eq_cc_antichains=(n1:1,n2:4,n3:18,n4:166,n5:7579,hits=0) sectors_10_11=(n1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25709578](https://doi.org/10.5281/zenodo.25709578) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25703888](https://doi.org/10.5281/zenodo.25703888) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25702743](https://doi.org/10.5281/zenodo.25702743) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25699307](https://doi.org/10.5281/zenodo.25699307) |
| 1.0.0 | 2026-12-09 | [10.5281/zenodo.24990100](https://doi.org/10.5281/zenodo.24990100) |

## Cite

```bibtex
@misc{jung24990099,
  author = {Jung, Henry Chan},
  title = {A twelve-argument framework without stable extensions whose semi-stable extensions are stable-realizable},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25709578}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
