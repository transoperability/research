# Quandle automorphism groups of products of nonabelian simple groups and finite abelian groups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-25 · Preprint · 20 pages

[Version DOI: 10.5281/zenodo.25618349](https://doi.org/10.5281/zenodo.25618349) · [All versions: 10.5281/zenodo.25003725](https://doi.org/10.5281/zenodo.25003725) · [Zenodo record](https://zenodo.org/records/25618349) · [한국어](README_KO.md)

**Keywords:** quandle, rack, automorphism group, conjugation quandle, nonabelian simple group, direct product, PSL(2, q), PGL(2, q), PGammaL(2, q), B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Gigel Militaru asked which finite groups are automorphism groups of finite racks or quandles (Question 1 of arXiv:2612.01235), realized every finite abelian group (Corollary 3.2), and gave a criterion for centerless groups through conjugation quandles (Proposition 3.8). For a direct product G of nonabelian simple groups, repeated factors allowed, we build a normal subset D(G) from two-coordinate blocks arranged along a path, so that exchanging equal factors does not preserve it. For G = A₅ × A₅ and the 156-element set D⁽²⁾, two separately written programs find that exactly 3,600 = |Inn (G)| of the 28,800 automorphisms of G preserve D⁽²⁾; with Proposition 3.8 this gives Aut (D⁽²⁾, ⊳) ≅ A₅ × A₅. For A₅³, only the identity among the six coordinate permutations preserves the block supports of D⁽³⁾. Full enumeration gives 240 automorphisms for the disjoint unions of Militaru’s quandles for V₄ and C₄ with a twelve-element class of A₅, and confirms his abelian quandles in ten cycle decompositions of nine small abelian groups. A lemma separating the abelian from the centerless part is checked by the Lean 4 kernel. We also verify explicit selectors, with no input from, for PSL(2, 7) (a 24-element class of order-7 elements, with Stab_(Aut (PSL(2, 7)²))(D⁽²⁾) = Inn (PSL(2, 7)²) of order 28,224 among 225,792 automorphisms) and A₆ (where every single conjugacy class has stabilizer of order at least 720 in Aut (A₆) of order 1,440, while the two-class union 3A ∪ 5A of 112 elements has stabilizer Inn (A₆) of order 360). We further verify explicit selectors for PSL(2, 8) (9A of size 56 and 7A of size 72, stabilizer Inn (PSL(2, 8)) of order 504 in PΓL(2, 8) of order 1,512) and prove unconditionally that for every prime p ≥ 5, the unipotent class pA of size (p² − 1)/2 is a single-class selector in Aut (PSL(2, p)) = PGL(2, p), verified by full enumeration for p ∈ {5, 7, 11, 13} (including p = 11 of order 660 and p = 13 of order 1,092). Extending this to arbitrary prime powers q = p^(k) ≥ 4, constructs explicit selectors for the entire family PSL(2, q) without the classification-based selector input of (using the classical facts that PSL(2, q) is simple for q ≥ 4 and Aut (PSL(2, q)) = PΓL(2, q); see): a single semisimple class of size q(q + 1) for q = 2^(k) (k ≥ 3), and a two-class union of sizes (q² − 1)/2 + q(q + 1) for odd q = p^(k) (k ≥ 2, q ≠ 9), verified by finite-field computation for q ∈ {8, 16, 25, 27} (orders up to 9,828). Consequently, Aut (D(G)) ≅ G and Aut (Q(A) ⊔ D(G)) ≅ A × G hold unconditionally for every finite abelian group A and every nonempty product G of groups PSL(2, q) (q ≥ 4). Addressing Open Question 2, we further prove unconditionally that every almost simple group PGL(2, q) (odd q = p^(k) ≥ 5, including q = 9) and every full automorphism group PΓL(2, q) (q ≥ 4) is realized as Aut (C, ⊳) for an explicit normal subset C (a single outer conjugacy class of size q(q + 1) for PGL(2, q); for PΓL(2, q) with p odd, the Frobenius orbit of that class together with the class of σ, size 210 at q = 9), verified by pure-integer finite-field enumeration (including full conjugation-closure checks at q = 9) for PGL(2, 9), PGL(2, 25), PΓL(2, 8), and PΓL(2, 9).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-quandle-aut-abelian-semisimple-reproduction-1.0.7.zip | 212,793 | `de0f33fff426db918d32cf386787e49be4a61c9156902a1c6eaa5b2e2a65d443` | [Zenodo](https://zenodo.org/records/25618349/files/mathematica-quandle-aut-abelian-semisimple-reproduction-1.0.7.zip?download=1) |
| [Jung_2026_mathematica-quandle-aut-abelian-semisimple.pdf](Jung_2026_mathematica-quandle-aut-abelian-semisimple.pdf) | 163,800 | `d199bca6494e43282ed30baf782fa220a83b54fd455c81dc0508494c7171015a` | [Zenodo](https://zenodo.org/records/25618349/files/Jung_2026_mathematica-quandle-aut-abelian-semisimple.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean-toolchain`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MilitaruV11QuandleAlgebra.lean`: `'MilitaruV11QuandleAlgebra.s2_self_dist' depends on axioms: [propext]`
- `verify_crosscheck.py` (-ISB, -ISBO): `QUANDLE_CROSSCHECK_PASS a5sq_c12=(D=156,stab1=60,id=3600,swap=0) class_counterexample=(c20:120->7200,c15:120->14400) q18`
- `verify_v11_addendum01_stamp_fixes.py` (-ISB, -ISBO): `V11_ADDENDUM01_PASS total_28800=28800 c12_d2=(id:3600,swap:0) class_counterexample=(C20:14400,C15:14400) nc2_aut=(disjoi`
- `verify_v11_quandle_abelian_semisimple.py` (-ISB, -ISBO): `V11_QUANDLE_ABELIAN_SEMISIMPLE_PASS abelian_staircase=10/10 a5x2_stab=3600/28800(swap_hits=0,D2_size=156) a5x3_rigid=1/6`
- `verify_v12_simple_selectors.py` (-ISB, -ISBO): `V12_SIMPLE_SELECTORS_PASS a5_d2_gen=3600 psl27=(168,336,D2=528,stab=28224,swap=0) a6=(360,1440,min_single_stab=720,C=112`
- `verify_v13_psl_family.py` (-ISB, -ISBO): `V13_PSL_FAMILY_PASS psl28=(504,1512,9A=56:stab=504,7A=72:stab=504,neg=(1512,1512,1512)) psl2_5=(60,120,C=12,stab=60,neg_`
- `verify_v14_all_psl2q.py` (-ISB, -ISBO): `PSL2Q_ALL_VERIFIED psl2_8=(504,72) psl2_16=(4080,272) psl2_25=(7800,312,650) psl2_27=(9828,364,756) neg_f4_in_f16_cosets`
- `verify_v15_almost_simple_psl2q.py` (-ISB, -ISBO): `ALMOST_SIMPLE_PSL2Q_VERIFIED pgl2_9=(720,90) pgammal2_9=(1440,C=210,normal=1,old_fail=90/90) pgammal2_8=(1512,84) pgl2_2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-25 | [10.5281/zenodo.25618349](https://doi.org/10.5281/zenodo.25618349) |
| 1.0.6 | 2026-12-25 | [10.5281/zenodo.25614535](https://doi.org/10.5281/zenodo.25614535) |
| 1.0.3 | 2026-12-20 | [10.5281/zenodo.25447424](https://doi.org/10.5281/zenodo.25447424) |
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25293217](https://doi.org/10.5281/zenodo.25293217) |
| 1.0.1 | 2026-12-16 | [10.5281/zenodo.25276497](https://doi.org/10.5281/zenodo.25276497) |

## Cite

```bibtex
@misc{jung25003725,
  author = {Jung, Henry Chan},
  title = {Quandle automorphism groups of products of nonabelian simple groups and finite abelian groups},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618349}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
