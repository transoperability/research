# Bordered Hadamard Sign Matrices in Orders n ≡ 1 (mod 4): Mod-4 Congruence Tightening, Barba-Bound Gap, and One-Step Sign Fixed Points

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25617535](https://doi.org/10.5281/zenodo.25617535) · [All versions: 10.5281/zenodo.25301595](https://doi.org/10.5281/zenodo.25301595) · [Zenodo record](https://zenodo.org/records/25617535)

**Keywords:** Hadamard matrices, Barba bound, determinant maximization, combinatorial design, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We investigate maximal-determinant {±1} sign matrices of order n ≡ 1 (mod 4) obtained by bordering an m × m Hadamard core R (m = n − 1 = 4k ≥ 4) with a single row v^(T) and column u ∈ {±1}^(m). Extending our companion study of orders n ≡ 3 (mod 4) (Companion n ≡ 3 study: Concept DOI 10.5281/zenodo.24887370, v1.0.1), we record, with self-contained proofs and exact replay, three results: (i) an exact Schur-complement determinant formula | X_m+1(u,v)| = m^(m)/(2)-1(m + |Rv|_1) at u_(i) = −sgn ((Rv)_(i)) (either sign if zero), proving a strict gap below Barba’s bound B_m+1 = √(2m+1) m^m/2 for every m ≥ 8 (including the Barba-square order n = 13); (ii) a universal mod-4 congruence invariant (Rv)_(i) ≡ (Rv)₀ (mod 4) recovering the known maximal-excess ceilings ∥Rv∥₁ ≤ 20 at m = 8 and ∥Rv∥₁ ≤ 36 at m = 12 for all Hadamard cores (Best 1977; Schmidt–Wang 1977; Farmakis–Kounias 1987), both attained by Sylvester H₈ and Paley Type I H₁₂, together with an explicit order-16 non-bent Hadamard core with max_(v)∥Rv∥₁ = 56 (|det X₁₇| = 19,327,352,832, det²/B₁₇² = 27/44); and (iii) exact one-step sign fixed points T(v) = sgn (R^(T)sgn (Rv)) = v for the canonical determinant-maximizing witnesses of H₄, H₈, and the bent witness H₁₆v = 4v (with exhaustive counts 16/16,256/256, and 51,200/65,536), contrasted with a non-fixed witness for H₁₂.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bordered-hadamard-sign-matrices-orders-n-reproduction-1.0.3.zip | 123,761 | `c95a357535a9250f00315c94c683c03566a832bbb3ae555e7af090b462927da1` | [Zenodo](https://zenodo.org/records/25617535/files/bordered-hadamard-sign-matrices-orders-n-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_bordered-hadamard-sign-matrices-orders-n.pdf](Jung_2026_bordered-hadamard-sign-matrices-orders-n.pdf) | 109,172 | `62f03d706295f7bf0afe35802f10dbe5b4ed53a849c66e1467224b44e3737f0a` | [Zenodo](https://zenodo.org/records/25617535/files/Jung_2026_bordered-hadamard-sign-matrices-orders-n.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_bordered_hadamard_barba.py` (-ISB, -ISBO): `VERIFICATION_OK: n in {5, 9, 13, 17} exhaustive mod-4, L1, Bareiss canonical witnesses, fixed4=16 fixed8=256 fixed16=512`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25617535](https://doi.org/10.5281/zenodo.25617535) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25549714](https://doi.org/10.5281/zenodo.25549714) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25301596](https://doi.org/10.5281/zenodo.25301596) |

## Cite

```bibtex
@misc{jung25301595,
  author = {Jung, Henry Chan},
  title = {Bordered Hadamard Sign Matrices in Orders n ≡ 1 (mod 4): Mod-4 Congruence Tightening, Barba-Bound Gap, and One-Step Sign Fixed Points},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25617535}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
