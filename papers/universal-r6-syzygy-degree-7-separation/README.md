# Universal R6 Syzygy and Degree-7 Separation for Worley's Problem 3(b)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25825551](https://doi.org/10.5281/zenodo.25825551) · [All versions: 10.5281/zenodo.25825550](https://doi.org/10.5281/zenodo.25825550) · [Zenodo record](https://zenodo.org/records/25825551)

**Keywords:** standard Young tableaux, Worley's Problem 3(b), shifted symmetric functions, Gelfand model, Frobenius coordinates, R6 syzygy, B2AGI, Transoperability, Theory of Transoperability, ToT, $R_6$ syzygy

## Abstract

We study the algebraic structure of the downward census invariants R_(k)(λ) = (n)_(k)d_(n − k)(λ)/f^(λ) in the tree 𝒯 of standard Young tableaux, addressing sub-questions around Worley’s Open Problem 3(b) as formulated by Dale R. Worley (arXiv:2509.25446v3) and investigated by Mayeul Degans (arXiv:2612.31679v2). Global injectivity of the full census map λ ↦ d(λ) up to transposition for n ≥ 91 and unpaired Frobenius rank r ≥ 3 remains open. We establish four exact results: (1) a Gelfand-model square-character expansion expressing d_(n − k)(λ) and R_(k)(λ) in terms of normalized central characters ω_(μ)(λ) via Frobenius–Schur indicator +1; (2) a universal integer-coefficient polynomial syzygy expressing R₆(λ) in terms of (n, R₃, R₄, R₅) for all n ≥ 6; (3) Frobenius-coordinate injectivity of ({P_(2m)}_(m ≥ 0), P₁²) for all partitions with r ≤ 2 unpaired Frobenius pairs, contrasted with an explicit n = 27 Durfee-2 collision on (n, R₃, R₄, R₅, R₆) separated by R₇ with gap 60,480; and (4) three infinite families of non-transpose pairs of arbitrary size n(C) = 50 + ∑_(c ∈ C)(2c + 1) matching all {P_(2m)}_(m ≥ 0), P₁², R₀…R₆, and f^(λ) simultaneously while separating at k = 7 with C-independent gaps 3,024,000, 4,523,904, and 435,456. All finite arithmetic identities, structure constants, and family verifications are checked by a standalone integer-only Python script, a float-free ISO C99 program, and pure-Init Lean 4 theorems included in the accompanying archive.

Open question. Higher-degree syzygies among {R_(k)}_(k ≥ 7). Theorem (in the paper) eliminates R₆ as an integer polynomial in (n, R₃, R₄, R₅). Are there further polynomial syzygies among {R_(k)(λ)}_(k ≥ 7) in the parity-even shifted symmetric algebra, or are {R₃, R₄, R₅, R₇, R₈, R₉, …} algebraically independent?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-r6-syzygy-degree-7-separation.pdf |  | `491c059013b6a9b125a2b1b44561a4dc244f88f8a00d6ced13aaac985d9b94ae` | [Zenodo](https://zenodo.org/records/25825551/files/Jung_2026_universal-r6-syzygy-degree-7-separation.pdf?download=1) |
| universal-r6-syzygy-degree-7-separation-reproduction-1.0.0.zip |  | `db6f23905c5f3e1220bed8bc0a3ac6ddd043eed75bfcd467ce009f2b0ba8d638` | [Zenodo](https://zenodo.org/records/25825551/files/universal-r6-syzygy-degree-7-separation-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_degans_2612_31679.c` (-O0, -O3): `STATUS=PASS_ALL`
- `verify_degans_2612_31679.lean`: `'WorleyCensusSyzygy.thm16_nicomachus_cubic_sum' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_degans_2612_31679.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25825551](https://doi.org/10.5281/zenodo.25825551) |

## Cite

```bibtex
@misc{jung25825550,
  author = {Jung, Henry Chan},
  title = {Universal R6 Syzygy and Degree-7 Separation for Worley's Problem 3(b)},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25825551}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
